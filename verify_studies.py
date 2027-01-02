#!/usr/bin/env python3
"""Verify repository evidence and replay released analytical computations offline."""
from pathlib import Path
import argparse
import csv
import hashlib
import json
import math
import shutil
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent
INDEX = json.loads((ROOT / "study-index.json").read_text(encoding="utf-8"))

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def run(script, *args):
    return subprocess.check_output(
        [sys.executable, str(script), *map(str, args)], cwd=script.parent, text=True
    )

def verify_manifest(release):
    manifest = load(release / "release-manifest.json")
    for record in manifest["files"]:
        path = release / record["path"]
        data = path.read_bytes()
        require(len(data) == record["bytes"], f"Wrong size: {path}")
        require(hashlib.sha256(data).hexdigest() == record["sha256"], f"Wrong SHA256: {path}")
        git_id = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        require(git_id == record["source_git_blob_sha1"], f"Wrong source blob: {path}")
    print(f"PASS: {len(manifest['files'])} mirrored source files match the manifest.")
    for artifact in manifest["external_files"]:
        print(f"LINK ONLY (not downloaded by verifier): {artifact['url']}")

def unpack(path, destination):
    destination.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path) as archive:
        for member in archive.infolist():
            require((destination / member.filename).resolve().is_relative_to(destination.resolve()),
                    f"Unsafe archive path: {member.filename}")
        archive.extractall(destination)

def speech(release, temp):
    data = release / "data"
    trial_rows = rows(data / "original-trials.csv")
    metadata = load(data / "original-metadata.json")
    for model, meta in metadata.items():
        folder = temp / "inputs" / ("sxf-v2-" + model)
        folder.mkdir(parents=True)
        (folder / "metadata.json").write_text(json.dumps(meta))
        with (folder / "trials.csv").open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(trial_rows[0]))
            writer.writeheader()
            writer.writerows(row for row in trial_rows if row["model"] == model)
    run(release / "protocol/benchmark.py", "aggregate", data, temp / "inputs", temp / "output")
    for name in ("summary.csv", "trials.csv", "paired_differences.csv", "metadata.json",
                 "analysis.json", "validation.json"):
        require((temp / "output" / name).read_bytes() == (data / ("original-" + name)).read_bytes(),
                f"Regenerated artifact differs: {name}")
    print("PASS: all six original STT aggregation outputs byte-identical; 2,880 trials.")

def ocr(release, temp, archive_path):
    if archive_path is None:
        print("SKIP: OCR decision replay requires the linked source archive; use --ocr-archive.")
        return
    record = next(f for f in load(release / "release-manifest.json")["external_files"]
                  if f["path"] == "data/moneytrace-evidence.zip")
    data = archive_path.read_bytes()
    require(len(data) == record["bytes"] and hashlib.sha256(data).hexdigest() == record["sha256"],
            "Supplied OCR archive differs from the original source archive")
    unpack(archive_path, temp / "ocr")
    result = json.loads(run(temp / "ocr/verify.py"))
    require(result == {
        "v03": {"calls": 360, "policy_decisions": 3240, "gate_decisions": 2160},
        "final": {"calls": 360, "policy_decisions": 3240, "gate_decisions": 1800},
        "repeat": {"raw_hash_equal": 60, "all_policy_values_equal": 60},
        "primary": {"wrong": 4, "eligible": 24, "wrong_scale": 100}
    }, "OCR published replay counts differ")
    print("PASS: 720 OCR calls, 6,480 policy decisions, 3,960 gate decisions, 60 repeat hashes.")

def gemini(release, temp):
    # Copy to temporary directory so import caches cannot change released files.
    data = temp / "gemini"
    shutil.copytree(release / "data", data)
    actual = json.loads(run(data / "analyze.py"))
    expected = load(data / "summary.json")
    for key in ("baseline", "clean", "other", "pilot", "expansion", "secondary",
                "noise_original", "noise_added", "accent"):
        require(actual[key] == expected[key], f"Gemini group differs: {key}")
    require(actual["interval_pp"] == expected["bootstrap"]["interval_pp"], "Gemini bootstrap differs")
    for key, published in (
        ("elapsed_seconds", "offline"), ("connection_seconds", "connection"),
        ("first_text_seconds", "first_text"), ("last_final_minus_stream_end_seconds", "final_minus_send_end")
    ):
        for stat, value in actual[key].items():
            require(math.isclose(value, expected["latency"][published][stat], rel_tol=1e-12, abs_tol=1e-12),
                    f"Gemini latency differs: {key}/{stat}")
    require(math.isclose(actual["offline_throughput"], expected["offline_throughput"], rel_tol=1e-12),
            "Gemini throughput differs")
    require(actual["verified_transcripts"] == 240, "Gemini v1.0 transcript count differs")
    extension = load(data / "summary-v1.1.json")
    require(json.loads(run(data / "analyze-workplace.py")) == extension["workplace"]["models"],
            "Gemini workplace aggregate differs")
    require(extension["final_transcripts"] == 260 and extension["paired_conditions"] == 130,
            "Gemini collection size differs")
    print("PASS: 260 transcripts, published WER groups, bootstrap, latency fields and workplace diagnostics.")

def claude(release, temp):
    assets = release / "assets"
    unpack(assets / "sxf-claude-5-6-evidence.zip", temp / "history")
    run(temp / "history/verify.py")
    require(rows(temp / "history/ground_truth.csv") == rows(assets / "ground_truth.csv"),
            "Historical reference values differ")
    require(len(rows(assets / "runs.csv")) == 24, "Historical ledger count differs")
    print(run(assets / "verify-extension.py").strip())
    print("PASS: six historical reference balances and 24+12 session ledger counts; not a full transcript rescore.")

CHECKS = {"speech-to-text-benchmark": speech, "invoice-ocr-benchmark": ocr,
          "gemini-transcribe-benchmark": gemini, "claude-sonnet-5-6-vs-5-5-benchmark": claude}

def main():
    require(__debug__, "Do not run with -O: original verifiers use assertions.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("study", nargs="?", choices=[item["slug"] for item in INDEX["studies"]])
    parser.add_argument("--ocr-archive", type=lambda p: Path(p).resolve(), help="Authorized local copy of the linked original OCR evidence ZIP")
    args = parser.parse_args()
    for item in INDEX["studies"]:
        slug = item["slug"]
        if args.study and args.study != slug:
            continue
        print(f"\n=== {slug} {item['version']} ===", flush=True)
        if slug == "google-ai-mode-vs-chatgpt-search":
            subprocess.run([sys.executable, str(ROOT / "verify_release.py")], check=True)
            quality = ROOT / item["assessment_release"]["path"]
            for record in load(quality / "release-manifest.json")["files"]:
                payload = (quality / record["path"]).read_bytes()
                require(len(payload) == record["bytes"], f"Wrong size: {record['path']}")
                require(hashlib.sha256(payload).hexdigest() == record["sha256"], f"Wrong digest: {record['path']}")
            subprocess.run([sys.executable, str(quality / "analyze-quality.py"), "--check"], check=True)
            continue
        release = ROOT / item["path"]
        if slug == "ai-search-citation-quality":
            search = ROOT / "studies" / "google-ai-mode-vs-chatgpt-search"
            print(run(release / "analyze.py", "--benchmark", search / "v2027.1",
                      "--quality", search / "v2027.2", "--check"), end="")
            continue
        verify_manifest(release)
        with tempfile.TemporaryDirectory(prefix="sxf-replay-") as directory:
            if slug == "invoice-ocr-benchmark":
                ocr(release, Path(directory), args.ocr_archive)
            else:
                CHECKS[slug](release, Path(directory))
    print("\nPASS: completed evidence and computation checks (see any explicit skips above). No independent review or inference rerun implied.")

if __name__ == "__main__":
    main()
