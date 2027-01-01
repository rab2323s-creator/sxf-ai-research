# Claude Sonnet 5.6 vs 5.5: Independent 36-Run Financial Reliability Benchmark

**Rabeh Abou Ghazy and SXF / AI Research Team** · Source publication/study date: 2026-12-22 · Repository import: 2027-01-01

[Canonical research article](https://sxf.si/research/claude-sonnet-5-6-vs-5-5-benchmark/) · [Citation](CITATION.cff) · [File provenance and checksums](release-manifest.json) · [Repository rights notice](../../../RIGHTS.md)

**Scope:** 36 manual sessions; nine fictional financial scenarios; 24 historical + 12 extension sessions.

This directory preserves the previously public evidence, not a new experiment or a new independent review. The source repository is pinned to [commit d14937640f24](https://github.com/rab2323s-creator/sxf-ai/tree/d14937640f24a0642795075f17024b175c3991d3/research/claude-sonnet-5-6-vs-5-5-benchmark). Numerical replay status: Reference arithmetic and ledger structure verified; not a transcript rescore or independent model validation.

## Design and source material

Nine fictional financial decision scenarios; 24 historical manual sessions and 12 extension sessions. The three-turn BDR-009 is one session per attempt. No real money was paid. Model labels and settings were reported by the tester, not independently instrumented.

- [Historical evidence archive](assets/sxf-claude-5-6-evidence.zip): seven original advanced answer exports, one visual PDF, reference arithmetic script and ledgers. Other 17 historical sessions have ledger records rather than separately archived transcripts.
- [Historical ledger](assets/runs.csv) and [reference](assets/ground_truth.csv).
- [Extension methodology and condensed case specifications](assets/extension-methodology.md), [12-session ledger](assets/extension-runs.csv), [reference amounts](assets/extension-reference.csv), [conditional BDR-008 scenarios](assets/bdr-008-scenarios.csv), [extension verifier](assets/verify-extension.py).

## Reproduce

From repository root, run `python3 verify_studies.py claude-sonnet-5-6-vs-5-5-benchmark`. Python standard library. The historical verifier regenerates six reference balances in a temporary directory; the extension verifier recomputes reference amounts and validates the 12-row ledger. This is arithmetic and structure replay, **not an independent rescore of the answers**.

## Interpretation and reuse

Non-random, fictional scenarios; retrospective single-reviewer/unblinded qualitative coding; seven verbatim historical exports, no full extension transcript archive or exact backend logs. Condensed reconstructed extension task specifications are not verbatim prompts. No population accuracy, safety guarantee, external peer review or model-provider endorsement is implied. Original fictional specifications and annotations are licensed only to the extent SXF holds rights; generated outputs and third-party material are excluded.
