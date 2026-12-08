SUPPLEMENT S1
Quantum Programming Languages: A Comparative Survey of Guarantees for Reuse
Simone Faro, Francesco Pio Marino and Gabriele Messina
Dataset version 1.4 | 8 December 2026

Using a decision
Find a cell in evidence_register.csv by its permanent family-dimension ID.
For instance, F19-UC concerns Quingo inversion. Read the component, recorded
edition, operational criterion and rationale together. A positive entry (+)
needs a witness for at least one stated case. X is an explicit or closed-model
exclusion for the examined object. A question mark records an evidence gap.
closure_condition identifies what could settle each open cell. On the UC
dimension, AU, INV and CAU indicate automatic uncomputation, inversion and
structured compute-act-uncompute. One cell can have several subtypes.

Follow source_keys into cell_sources.csv. Each row gives the location, role
and cited edition of a source used for one cell. Go to source_catalog.csv
for its full bibliography record. A source may establish a claim, supply
context, limit its scope, or document a gap. For F25-VER, r198 gives the
embedding and r077/r078 qualify a proof dependency and identify the revision.
A citation to the source catalog is sufficient when a software version is
unpinned. An access date identifies the reading and does not freeze a site.

Coverage
29 families across 8 dimensions yield 232 decisions. There are 182 positive
cells, 32 scoped exclusions and 18 unresolved cells. The 291 cell-source links
use 157 distinct records from the 209-entry bibliography. The 29 representative
passports illustrate one scoped claim per family and link to 37 positive cells.
WP01 and WP02 are included in those 29 and also appear in worked_passports.csv.
The passports were selected to illustrate documented guarantees, with priority
given to cleanup, restoration and verification when the evidence permitted.

Files
evidence_register.csv     All 232 decisions and their grounds.
cell_sources.csv          Per-cell source links, locations and evidence roles.
criteria.csv              The eight positive-entry criteria in manuscript Table 5.
family_records.csv        The 29 family narratives used in Section 8.
source_catalog.csv        Bibliography records and URLs keyed by stable IDs.
historical_locators.csv   Historical locator transcriptions and edition mappings.
guarantee_passports.csv   The eight fields of each of the 29 selected claims.
worked_passports.csv      The two worked Table 6 records in their original schema.
data_dictionary.csv       Fields and interpretations for each of the other CSVs.
manifest.json             Release counts, provenance and SHA-256 values.
CITATION.cff              Authors, title, version, date and citation metadata.
LICENSE.txt               CC BY 4.0 for the authors' original dataset material.
validate.py               Cross-checks and byte verification using Python 3.9+.

Source editions and reading the CSVs
The working fields are English. Historical transcriptions retain original
wording from the earlier archive, including Italian. Read a historical locator
against historical_locator_edition_url. For 49 active associations the previous
locator points to a different edition of the same work. A shared URL can also
be mutable. The claim_version field identifies the cited work or the historical
edition at the given locator. It does not assign that edition's release number
to a later implementation.

The locator_status categories in this release are recorded_pinpoint (104),
recovered_historical_locator (163) and revision_pinpoint (24). Nine previously
generic source links now identify a specific section, operation or API entry.
A pinpoint is a bibliographic aid. Each decision still depends on whether the
identified evidence meets its criterion. Eighteen cells have a closure condition.

Import all CSV columns as text (UTF-8, comma delimiter, double-quoted fields,
CRLF record endings). Embedded JSON and lists of stable keys are data. Preserve
literal +, ? and @adjoint. Catalog keys r010/r146 point to the same QuantumCircuit
URL and r013/r118 to the same Guppy ownership URL. The keys retain separate
bibliography entries, reference numbers and citation contexts for compatibility.
Historical source matches and the release dates record distinct events.

Changes from 1.3
F26-ENT changed from + to ?. Section 7.1 of the ScaffCC preprint describes
a control-side check that can leave a target entangled after two identical
CNOTs separated by a target Hadamard. The original source is still linked.
All other 231 codes and all UC subtypes are retained. The change to F23-OWN
predates this release. Older states stay traceable in historical_locators.csv.
The release also specifies the Granthi, QML, Jasp, Qunity, Qualtran, Qutes,
PennyLane, Tower, CUDA-Q and QWIRE evidence boundaries, adds source roles and
closure conditions, and adds a validator. F18-FLOW distinguishes the source
of a measurement bit from the operation that reads it to select a program.
Date fields for author confirmation record the check reported for the earlier
release. Revised evidence is marked separately. The survey is documentary.
The earlier release history is v1.2 (two worked passports), v1.2.1 (English
historical version statements), and v1.3 (one passport for each family).

Verifying the release
After extracting this archive, run python validate.py from its directory.
To compare the release with the paper, also supply its exact .tex and .pdf:
  python validate.py --tex PATH/TO/main.tex --pdf PATH/TO/main.pdf
This checks the manuscript matrix, family-profile codes and source keys,
the data joins, and the byte hashes of both manuscript files. A hash identifies
the bytes of one file. Compiling again can change a PDF hash.

When finalizing a revised package, update the source, dataset version and
metadata as appropriate and inspect the compiled PDF first. For a new release, use its version-specific URL in the paper and citation.
Run:
  python validate.py --tex PATH/TO/main.tex --pdf PATH/TO/main.pdf --refresh-hashes
  python validate.py --tex PATH/TO/main.tex --pdf PATH/TO/main.pdf
Build the distribution ZIP after this step and compute a separate SHA-256 for
the final ZIP. The manifest excludes itself and the containing ZIP to avoid
a circular hash. Keep the ZIP checksum alongside the download.

Citation and access
Cite the authors, title and version in CITATION.cff and the GitHub release:
https://github.com/GabrieleMessina/quantum-programming-languages-survey-data/releases/tag/v1.4
The release provides the dataset ZIP and its SHA-256 checksum.
CC BY 4.0 applies to the authors' original material as described in
LICENSE.txt. Links to other works preserve their own terms.
