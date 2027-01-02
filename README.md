# SXF AI Research

**Original AI benchmarks, public research evidence and reproducible analysis.**

Maintained by [Rabeh Abou Ghazy](https://www.linkedin.com/in/rabeh-abou-ghazy/) and [SXF / AI Research Team](https://sxf.si/research/). The website is the canonical publication venue; this repository is the central evidence and code archive. Each study has its own version, documented design, original public artifacts, provenance and limitations. We preserve negative findings and avoid combining incomparable evaluations into a single leaderboard.

## Research index

| Study | Evidence and scope | Canonical article |
| --- | --- | --- |
| [Google AI Mode vs ChatGPT Search (2027) — v2027.2](studies/google-ai-mode-vs-chatgpt-search/v2027.2/) · [Original acquisition v2027.1](studies/google-ai-mode-vs-chatgpt-search/v2027.1/) | 100 questions; 600 attempts; 3 rounds; 599 reported numeric ratings; 10 topics | [Read study](https://sxf.si/research/google-ai-mode-vs-chatgpt-search/) |
| [AI Search Citation Quality — v1.0](studies/ai-search-citation-quality/v1.0/) | Secondary analysis of 298 matched search pairs and 100 reported question means. Domain diversity, reference matching, quality and stability. | [Read study](https://sxf.si/research/ai-search-citation-quality/) |
| [Speech-to-Text Benchmark 2027: Whisper vs Parakeet vs Moonshine — v2.0](studies/speech-to-text-benchmark/v2.0/) | 2,880 trials; six CPU configurations; 40 readers; 160 audio variants | [Read study](https://sxf.si/research/speech-to-text-benchmark/) |
| [Invoice OCR Accuracy Benchmark: When Three Engines Agree on the Wrong Amount — v1.0](studies/invoice-ocr-benchmark/v1.0/) | 720 main OCR calls: 360 controlled, 300 new real-receipt calls, 60 repeated controlled calls; three engines | [Read study](https://sxf.si/research/invoice-ocr-benchmark/) |
| [Gemini Transcribe 1 vs. Gemini Transcribe Live 1: Independent Speech-to-Text Benchmark — v1.1](studies/gemini-transcribe-benchmark/v1.1/) | 130 paired conditions; 260 final transcripts; baseline, noise, accent and workplace groups | [Read study](https://sxf.si/research/gemini-transcribe-benchmark/) |
| [Claude Sonnet 5.6 vs 5.5: Independent 36-Run Financial Reliability Benchmark — v1.0](studies/claude-sonnet-5-6-vs-5-5-benchmark/v1.0/) | 36 manual sessions; nine fictional financial scenarios; 24 historical + 12 extension sessions | [Read study](https://sxf.si/research/claude-sonnet-5-6-vs-5-5-benchmark/) |


The research dates and edition names refer to the original studies, not new experiments. The four added collections are evidence imports on 1 January 2027. The search benchmark was collected 28–29 December 2026 UTC for the 2027 edition. No independent external peer review is claimed.

## Verify and reproduce

Clone the repository or download the ZIP. Tested on Python 3.12; the speech aggregation needs NumPy, and the OCR audit needs Pillow and matplotlib. Install the optional replay dependencies in a virtual environment:

~~~bash
python3 -m pip install -r requirements-replay.txt
python3 verify_studies.py
~~~

For one study only, call `python3 verify_studies.py STUDY_SLUG` (see [study-index.json](study-index.json)). The OCR archive replay is opt-in: obtain the linked archive under applicable terms, then run `python3 verify_studies.py invoice-ocr-benchmark --ocr-archive /path/to/moneytrace-evidence.zip`. Without it, the verifier checks mirrored files and reports that the OCR replay was skipped. The original search-only `python3 verify_release.py` remains available with no dependencies. All replay checks are offline and leave released evidence unchanged. Do not use Python's optimized mode, which disables assertions used by the original scripts.

| Study | What the verification establishes |
| --- | --- |
| Google AI Mode vs ChatGPT Search (2027) | Original capture checksums and three acquisition outputs reproduced; 100 reported question-level score summaries and both derived quality outputs verified. |
| AI Search Citation Quality | Original acquisition and assessment checksums verified, with all six numerical outputs reproduced offline. |
| Speech-to-Text Benchmark 2027: Whisper vs Parakeet vs Moonshine | Original aggregation reproduces all six published outputs byte-for-byte in the tested environment; audio/model inference not repeated. |
| Invoice OCR Accuracy Benchmark: When Three Engines Agree on the Wrong Amount | Local source-archive replay passed: 6,480 policy decisions, 3,960 gate decisions and 60 repeat hashes. Supply the linked archive separately to repeat the audit; no OCR inference repeated. |
| Gemini Transcribe 1 vs. Gemini Transcribe Live 1: Independent Speech-to-Text Benchmark | Both original analysis scripts pass and published WER groups, baseline bootstrap and extension diagnostics agree. No API rerun. |
| Claude Sonnet 5.6 vs 5.5: Independent 36-Run Financial Reliability Benchmark | Reference arithmetic and ledger structure verified; not a transcript rescore or independent model validation. |


Verification covers the published evidence and specified computations, not independent factual judgment, live reruns or real-world safety. The large speech audio corpus and OCR evidence ZIP are linked to immutable source snapshots, not mirrored; no model weights or private acquisition archives are included.

## Citation and provenance

Please cite the specific study using its citation file, version and canonical article. Root [CITATION.cff](CITATION.cff) cites the overall research collection; individual releases contain citation metadata or the original BibTeX citation. The [machine-readable study index](study-index.json) helps locate the evidence. New release manifests give the source snapshot, original Git blob identity, local SHA-256 and file size for each mirrored source file. The source documents retain their historical wording.

## Research integrity and reuse

Published numerical results and code are distinct from raw provider outputs and upstream materials. Researcher-owned original code is MIT; researcher-owned original data, analysis and writing are CC BY 4.0, subject to the precise grant in [RIGHTS.md](RIGHTS.md). Third-party licenses, provider-generated outputs and source corpus attributions remain separate. No third-party rights are granted by SXF. Please report methodological or reproducibility issues through [Issues](https://github.com/rab2323s-creator/sxf-ai-research/issues), specifying study, version and affected evidence.

We preserve prior release directories and document corrections in [CHANGELOG.md](CHANGELOG.md). No DOI assigned to this repository; no external endorsement is implied.
