# Al-Isabah biography view

Al-Isabah selects Sabiqah's biography view for its public-working book distribution. The [book profile](../profiles/sabiqah-view-v1.json) pins the protocol version and its owning repository revision. A viewer can ship another implementation of that protocol independently. [Protocol 1.1.0](https://github.com/yaqub0r/sabiqah/tree/75d0266d92784944cea580a4d4b5a2842196a363/docs/book-views/v1.1)

The [book's adoption binding](../compliance/publication/sabiqah-view.9dfb8cea.json) covers the [issued 9dfb8cea distribution](https://github.com/yaqub0r/al-isabah/releases/tag/public-working-9dfb8cea613329917ea9c932baaaef0bb842e966). The binding is stored alongside the book's publication records and identifies the original manifest and closure by their SHA-256 digests. That edition contains 12,303 public-working entries. Machine assessment marked 10,011 passed and 2,292 needing attention. The human-review field is `unreviewed` on all 12,303 entries. Readers must retain the actual per-entry findings, source attribution and rights.

Protocol 1.0.0 described biography text but lacked native bindings for each item's source and rights cohort and its corpus-specific review and progress. Version 1.1.0 adds these bindings in its biography profile. This book declaration records which view applies to the issued distribution. A directly importable view package also carries a protocol manifest and its checksummed sections and resources.

## Projecting the release

Use each record's stable `id` and `sourceOrdinal` to identify and order it. Printed numbers may repeat. Keep `title.arabic` and `title.english` apart from the body. Preserve `precedingMaterial`, page references, Arabic and English passages, formula occurrences, machine assessment, human review and unresolved findings. Each entry carries source identity and licensing. Retain the attribution and material exclusions in the public manifest. The book licenses eligible scholarly content under CC BY-NC-SA 4.0. Its rights matrix records which material qualifies. [Scholarly content rights](../SCHOLARLY_CONTENT_RIGHTS.md) · [Book rights matrix](../compliance/rights-matrix.al-isabah.v1.json)

The two Sabiqah editions examined for this adoption present 1,405 additional contextual rows through downstream section materialization. The canonical count covers the 12,303 entry records, including their approved preceding material. A reader combining historical material must identify the provenance and rights of each contributing cohort independently. The binding covers only members of the named book release. A consumer supplies its own edition identity for a mixed corpus, retains that edition for citations, and keys its reader reviews and reading progress to the specific corpus and item. Consumers should describe that assembly as a consumer projection.

## Verify the issued binding

From this checkout, extract the public release ZIP to a local directory. Its SHA-256 is `b87c2e09f76fbeb666100d8a7ef973715b8928ac4e0e3f677ca72cb563ecbe69`. Run the verifier against that directory.

```sh
python scripts/validate_sabiqah_view.py PATH_TO_EXTRACTED_DISTRIBUTION
```

Add `--sabiqah PATH_TO_SABIQAH_CHECKOUT` to verify the exact protocol schema in its pinned Git revision. The verifier applies the book's independent distribution and closure checks before comparing the complete binding. For a new edition, `--propose` prints a candidate binding for book review. Approval of a new release, its contents and any future change to its archive inventory follow the [public distribution contract](architecture/public-distribution.md). The original distribution and previously issued editions remain verifiable using their original manifests.
