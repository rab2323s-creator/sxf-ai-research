# Gemini Transcribe 1 vs. Gemini Transcribe Live 1: Independent Speech-to-Text Benchmark

**Rabeh Abou Ghazy and SXF / AI Research Team** · Source publication/study date: 2026-12-13 · Repository import: 2027-01-01

[Canonical research article](https://sxf.si/research/gemini-transcribe-benchmark/) · [Citation](CITATION.cff) · [File provenance and checksums](release-manifest.json) · [Repository rights notice](../../../RIGHTS.md)

**Scope:** 130 paired conditions; 260 final transcripts; baseline, noise, accent and workplace groups.

This directory preserves the previously public evidence, not a new experiment or a new independent review. The source repository is pinned to [commit d14937640f24](https://github.com/rab2323s-creator/sxf-ai/tree/d14937640f24a0642795075f17024b175c3991d3/research/gemini-transcribe-benchmark). Numerical replay status: Both original analysis scripts pass and published WER groups, baseline bootstrap and extension diagnostics agree. No API rerun.

## Design and source material

Paired offline vs live Gemini transcription: 100 baseline LibriSpeech utterances, ten repeated noise conditions and ten VCTK accent cases; version 1.1 adds ten VoiceCodeBench workplace cases. The extension preserves original v1.0 files. 130 paired conditions, 120 distinct utterances, 260 final transcripts. No pooled cross-corpus WER.

- [Source README and methods](data/README.md), [baseline/noise/accent JSON](data/results.json), [CSV](data/results.csv), [summary](data/summary.json).
- [Workplace JSON](data/workplace-v1.1.json), [CSV](data/workplace-v1.1.csv), [v1.1 summary](data/summary-v1.1.json).
- [Original analysis](data/analyze.py), [extension analysis](data/analyze-workplace.py) and [VoiceCodeBench non-audio license](data/VOICECODEBENCH-LICENSE.txt).

## Reproduce

From repository root, run `python3 verify_studies.py gemini-transcribe-benchmark`. Python standard library only. Original scripts validate transcript edit counts and workplace diagnostics; the repository verifier compares the returned aggregate groups and bootstrap/latency metrics against the published summaries. No API calls or raw audio downloads.

## Interpretation and reuse

Selected final transcript evidence, not full service payloads or event logs. Client timings are not server compute. Baseline bootstrap resamples readers; no equivalence claim. Workplace entity scores are exploratory and not format-invariant WER. Preserve LibriSpeech (Panayotov, Chen, Povey, Khudanpur, https://www.openslr.org/12/) and CSTR VCTK v0.92 (Yamagishi, Veaux, MacDonald, https://doi.org/10.7488/ds/2645) attribution under CC BY 4.0, and the VoiceCodeBench non-audio MIT license, copyright 2026 BeSimple AI. No source audio distributed. Original model outputs and third-party material are excluded from new SXF license grants.
