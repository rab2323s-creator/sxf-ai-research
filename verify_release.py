#!/usr/bin/env python3
"""Verify the publication manifest and rerun the released analysis without changing it."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
RELEASE = ROOT / "studies/google-ai-mode-vs-chatgpt-search/v2027.1"

def sha256_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def main():
    manifest = json.loads((RELEASE / "release-manifest.json").read_text(encoding="utf-8"))
    require(manifest["version"] == "v2027.1", "Unexpected release version")
    for record in manifest["files"]:
        path = RELEASE / record["name"]
        require(path.is_file(), f"Missing file: {path.name}")
        require(path.stat().st_size == record["size_bytes"], f"Size mismatch: {path.name}")
        require(sha256_file(path) == record["sha256"], f"Digest mismatch: {path.name}")
    print(f"PASS: {len(manifest['files'])} published files match the release checksums.")
    with tempfile.TemporaryDirectory(prefix="sxf-benchmark-") as temp:
        scratch = Path(temp)
        for record in manifest["files"]:
            shutil.copyfile(RELEASE / record["name"], scratch / record["name"])
        subprocess.run([sys.executable, str(scratch / "analyze.py")], check=True,
                       cwd=scratch, stdout=subprocess.DEVNULL)
        for name in ("results.json", "category-results.csv", "round-results.csv"):
            require((scratch / name).read_bytes() == (RELEASE / name).read_bytes(),
                    f"Reproduction output mismatch: {name}")
        results = json.loads((scratch / "results.json").read_text(encoding="utf-8"))
        require((results["scheduled"], results["questions"], results["rounds"]) == (600, 100, 3),
                "Unexpected collection counts")
        require(results["primary_paired"]["pairs"] == 298, "Primary matched count changed")
        require(results["strict_paired"]["pairs"] == 296, "Strict matched count changed")
    print("PASS: 600 attempts, 100 questions, 3 rounds; 298 primary / 296 strict pairs.")
    print("PASS: results.json, category-results.csv and round-results.csv reproduced byte-for-byte.")
    print("These checks establish computational reproducibility, not independent factual correctness.")

if __name__ == "__main__":
    main()
