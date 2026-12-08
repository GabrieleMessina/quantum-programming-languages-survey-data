# Quantum programming languages: evidence for reuse

Supplement S1 for *Quantum Programming Languages: A Comparative Survey of Guarantees for Reuse*, by Simone Faro, Francesco Pio Marino and Gabriele Messina.

[Download release v1.4](https://github.com/GabrieleMessina/quantum-programming-languages-survey-data/releases/tag/v1.4) for the dataset ZIP and its SHA-256 checksum. The authors’ original dataset material is licensed under [CC BY 4.0](LICENSE.txt).

## Using the dataset

- [Evidence register](evidence_register.csv) — 232 decisions across 29 families and eight dimensions, including the evidence needed to resolve each open cell.
- [Cell sources](cell_sources.csv) — 291 associations identifying the sources and their roles in each decision.
- [Guarantee passports](guarantee_passports.csv) — 29 representative claim records, including the two worked examples.
- [Data dictionary](data_dictionary.csv) and [full README](README.txt) — field definitions, coding rules, scope and release history.
- [Citation](CITATION.cff) — authors, release version and citable URL.

To verify a downloaded and extracted copy, run the following command from the dataset directory with Python 3.9 or later.

~~~sh
python validate.py
~~~
