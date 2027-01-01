# Speech-to-Text Benchmark 2027: Whisper vs Parakeet vs Moonshine

**Rabeh Abou Ghazy and SXF / AI Research Team** · Source publication/study date: 2026-12-07 · Repository import: 2027-01-01

[Canonical research article](https://sxf.si/research/speech-to-text-benchmark/) · [Citation](CITATION.cff) · [File provenance and checksums](release-manifest.json) · [Repository rights notice](../../../RIGHTS.md)

**Scope:** 2,880 trials; six CPU configurations; 40 readers; 160 audio variants.

This directory preserves the previously public evidence, not a new experiment or a new independent review. The source repository is pinned to [commit d14937640f24](https://github.com/rab2323s-creator/sxf-ai/tree/d14937640f24a0642795075f17024b175c3991d3/research/speech-to-text-benchmark). Numerical replay status: Original aggregation reproduces all six published outputs byte-for-byte in the tested environment; audio/model inference not repeated.

## Design and source material

Six local CPU configurations, 40 distinct LibriSpeech readers, four conditions (original recording, 10 dB and 0 dB white noise, telephone-band simulation), three warm repetitions. Accuracy uses the first repeat per condition; timing uses all repeats. The registered protocol is preserved in [protocol/README.md](protocol/README.md) with its historical planned-execution wording. The executed study is documented by [original-validation.json](data/original-validation.json) and the original workflow run.

- [Full trial ledger](data/original-trials.csv), [summary](data/original-summary.csv), [paired differences](data/original-paired_differences.csv) and [metadata](data/original-metadata.json).
- [Original evidence archive](data/original-evidence.zip), [dataset attribution](data/dataset.json), [audio manifest](data/manifest.csv), [editorial metrics](data/sxf-analysis.json) and [summary CSV](data/sxf-summary.csv).
- [Executed source code](protocol/benchmark.py), requirements and [historical CI recipe](protocol/sxf-stt-expanded.yml) (archived as documentation, not activated).
- The **31.8 MB audio corpus** stays at the [immutable source snapshot](https://github.com/rab2323s-creator/sxf-ai/blob/d14937640f24a0642795075f17024b175c3991d3/research/speech-to-text-benchmark/data/corpus.zip) rather than being duplicated. Its Git blob SHA-1 and size appear in the release manifest; per-audio SHA-256 digests are in the original manifest. Models and weights are not redistributed. The source citation is [citation.bib](data/citation.bib).

## Reproduce

From repository root, run `python3 verify_studies.py speech-to-text-benchmark` with NumPy installed. This reconstructs the six model input folders from the released trial CSV and metadata, executes the original aggregator in a temporary directory, and compares all six outputs. This verifies 2,880 recorded trials and numerical aggregation, not raw audio integrity or fresh inference. Exact bootstrap/rounding output can depend on the NumPy version; consult recorded metadata and dependencies.

## Interpretation and reuse

Hardware and runtime differences constrain timing comparisons. Read speech and synthetic perturbations do not represent all speech settings; possible training overlap. Intervals are exploratory, not a population-wide ranking. LibriSpeech by Vassil Panayotov, Guoguo Chen, Daniel Povey and Sanjeev Khudanpur, https://www.openslr.org/12/, CC BY 4.0; derivatives by SXF / AI. Preserve attribution and modifications. Model output/reference text is excluded from new SXF licensing beyond rights actually held. See [dataset.json](data/dataset.json) and the repository rights notice.
