# Invoice OCR Accuracy Benchmark: When Three Engines Agree on the Wrong Amount

**Rabeh Abou Ghazy and SXF / AI Research Team** · Source publication/study date: 2026-12-17 · Repository import: 2027-01-01

[Canonical research article](https://sxf.si/research/invoice-ocr-benchmark/) · [Citation](CITATION.cff) · [File provenance and checksums](release-manifest.json) · [Repository rights notice](../../../RIGHTS.md)

**Scope:** 720 main OCR calls: 360 controlled, 300 new real-receipt calls, 60 repeated controlled calls; three engines.

This directory mirrors the public summary, analysis code and report; the evidence ZIP is linked rather than redistributed. It is not a new experiment or a new independent review. The source repository is pinned to [commit d14937640f24](https://github.com/rab2323s-creator/sxf-ai/tree/d14937640f24a0642795075f17024b175c3991d3/research/invoice-ocr-benchmark). Numerical replay status: Published numeric/text replay passes; 6,480 policy decisions, 3,960 gate decisions and 60 repeat hashes. No OCR inference repeated. The archive was checked locally during import but is not included in this repository.

## Design and source material

Three OCR engines, 120 controlled synthetic images (360 calls), then 100 new real receipt images (300 calls) and 20 existing synthetic images repeated (60 calls). Thus 720 main calls, not 720 independent documents. Earlier development runs are separate. The original source [README](data/README.md) defines the evidence and protocol.

- [Research PDF](moneytrace-research.pdf)
- [Public source evidence archive (external immutable link)](https://github.com/rab2323s-creator/sxf-ai/blob/d14937640f24a0642795075f17024b175c3991d3/research/invoice-ocr-benchmark/data/moneytrace-evidence.zip) with controlled OCR text, real-receipt numeric spans, 23 synthetic sample images, policy and gate ledgers, versioned protocols, original code and development material.
- [Final summary](data/final_summary.csv), [controlled summary](data/v03_summary.csv), [audit](data/audit.json), [source citation](data/citation.bib).
- [Original verifier](data/verify.py), [final script](data/run_final.py) and [controlled script](data/v03_original.py).

## Reproduce

From repository root, run `python3 verify_studies.py invoice-ocr-benchmark` with Pillow and matplotlib installed. Download the original public evidence ZIP only if authorized under the applicable source terms. Pass its local path explicitly: `python3 verify_studies.py invoice-ocr-benchmark --ocr-archive /path/to/moneytrace-evidence.zip`. The verifier checks the archive against the published mirror manifest and extracts it in a temporary directory and runs the original offline audit. It checks 3,240 policy decisions per main run, 2,160 controlled and 1,800 final gate decisions, and 60 repeated OCR-text hashes and policy values. No OCR services or weights are accessed.

## Interpretation and reuse

The primary money-scaling failure is a synthetic stress test (4/24 families; all other 20 abstained), not a real-world prevalence estimate. The real receipt extractor is adapted and arithmetic policies abstain on eligible receipts. Raw real-document text, token geometry and receipt images are omitted. SROIE source: `jsdnrs/ICDAR2019-SROIE`, pinned revision `bffe40c26759f3376ec2b3ae9031dbba54cd587c`. Upstream dataset terms and rights remain applicable. The public evidence archive contains no new license grant for third-party materials. Only original researcher-owned content/code is covered by the repository's scoped licenses.
