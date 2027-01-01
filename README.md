# SXF AI Search Benchmark

**A persistent research repository for AI search evaluation.**

Maintained by [Rabeh Abou Ghazy](https://www.linkedin.com/in/rabeh-abou-ghazy/) and [SXF / AI Research Team](https://sxf.si/research/).

We collect repeated observations from AI-powered search interfaces and publish the questions, collection conditions, evidence, analysis code and limitations so that others can examine and reproduce our findings. This repository is designed for future study versions, additional engines and independently documented follow-up evaluations.

## Research index

| Release | Scope | Data and paper |
| --- | --- | --- |
| **v2027.1 — Google AI Mode vs ChatGPT Search** | 100 questions, 600 recorded attempts, 3 rounds, 10 topic groups | [2027 benchmark release](studies/google-ai-mode-vs-chatgpt-search/v2027.1/) · [Canonical paper](https://sxf.si/research/google-ai-mode-vs-chatgpt-search/) · [Research PDF](studies/google-ai-mode-vs-chatgpt-search/v2027.1/google-ai-mode-vs-chatgpt-search-benchmark-2027.pdf) |

The versioned folder is a faithful copy of the public SXF study data, not a new experiment. Collection took place on 28–29 December 2026 UTC for the 2027 edition.

## First release at a glance

| Measure | Google AI Mode | ChatGPT Search |
| --- | ---: | ---: |
| Scheduled attempts | 300 | 300 |
| Primary matched answers | 298 | 298 |
| Mean distinct copied candidate URLs | 7.54 | 2.33 |
| At least one draft reference host | 244/295 | 233/295 |
| Median copied words | 453.5 | 302 |
| Mean defined round-to-round URL-set Jaccard | 0.422 | 0.451 |
| Selected core-marker screen (32 questions) | 95/95 | 95/95 |

These are measures of the captured artifacts and a limited exploratory marker screen, not independently adjudicated all-claim accuracy or a ranking of the engines. The source bank and reference ledger, four known acquisition exceptions and sensitivity results are published alongside the data. The authors report reading and checking the entire corpus; per-item human scores and independent external review are not documented.

## Reproduce the results

Clone this repository or download the repository ZIP. Python 3.10+ is sufficient; no API keys, paid services or external Python packages are needed.

~~~bash
python3 verify_release.py
~~~

This checks the versioned file manifest, validates the 600-slot corpus and runs the original analysis in a temporary directory, comparing the regenerated JSON and CSV results to the published files. To run the original analysis directly:

~~~bash
cd studies/google-ai-mode-vs-chatgpt-search/v2027.1
python3 analyze.py
~~~

## Explore the data

- [100 questions](studies/google-ai-mode-vs-chatgpt-search/v2027.1/prompts.csv)
- [600-slot capture metadata](studies/google-ai-mode-vs-chatgpt-search/v2027.1/capture-metadata.csv)
- [Sanitized response corpus (ZIP)](studies/google-ai-mode-vs-chatgpt-search/v2027.1/response-corpus.zip)
- [Reference review ledger](studies/google-ai-mode-vs-chatgpt-search/v2027.1/reference-ledger.csv)
- [Core-marker rules](studies/google-ai-mode-vs-chatgpt-search/v2027.1/core-check-rules.json) and [evidence](studies/google-ai-mode-vs-chatgpt-search/v2027.1/core-check-evidence.csv)
- [Full results](studies/google-ai-mode-vs-chatgpt-search/v2027.1/results.json) · [category results](studies/google-ai-mode-vs-chatgpt-search/v2027.1/category-results.csv) · [round results](studies/google-ai-mode-vs-chatgpt-search/v2027.1/round-results.csv)
- [Collection manifest](studies/google-ai-mode-vs-chatgpt-search/v2027.1/collection-manifest.json) · [acquisition exceptions](studies/google-ai-mode-vs-chatgpt-search/v2027.1/acquisition-exceptions.csv)
- [Study codebook and methodology](studies/google-ai-mode-vs-chatgpt-search/v2027.1/README.md)

## Cite this research

Abou Ghazy, R., & SXF / AI Research Team. (2027 edition). *Google AI Mode vs ChatGPT Search (2027): A Benchmark of 100 Questions and 600 Search Attempts*. SXF / AI. Study version 2.0; repository release v2027.1. https://sxf.si/research/google-ai-mode-vs-chatgpt-search/

See [CITATION.cff](CITATION.cff) for machine-readable citation metadata and [citation.bib](studies/google-ai-mode-vs-chatgpt-search/v2027.1/citation.bib) for BibTeX. A DOI has not been assigned.

## Research integrity and reuse

Original provider output is not an authoritative source. We distinguish collected responses, draft expected claims, retrieved reference evidence and genuinely adjudicated findings. The corpus is a sanitized public derivative: an unrelated clipboard log is withheld; URL normalization and known exceptions are documented. No external peer review or independent all-claim scoring is claimed. Original analysis code is available under MIT; original researcher-authored materials owned by SXF are available under CC BY 4.0. Captured responses and other third-party material are excluded from these licenses. See [RIGHTS.md](RIGHTS.md) for the exact scope.

We welcome reproducibility reports and methodological corrections through the repository's [Issues](https://github.com/rab2323s-creator/sxf-ai-search-benchmark/issues). Please identify the study version and question/round where relevant.

## Versioning

The repository is intended to remain stable over time. Each benchmark cohort receives a separate study and release directory; future data and results must not silently overwrite prior releases. Corrections should be documented in [CHANGELOG.md](CHANGELOG.md).
