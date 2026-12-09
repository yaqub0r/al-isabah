# Al-Isabah biography view

Al-Isabah selects Sabiqah's biography view for its public-working book distribution. The [book profile](../profiles/sabiqah-view-v1.json) pins the protocol version and its owning repository revision. A viewer can ship another implementation of that protocol independently. [Protocol 1.1.0](https://github.com/yaqub0r/sabiqah/tree/75d0266d92784944cea580a4d4b5a2842196a363/docs/book-views/v1.1)

The book records a distinct binding for each issued distribution. Each binding identifies the original manifest and closure by their SHA-256 digests.

- [Current edition binding](../compliance/publication/sabiqah-view.2ffee44d.json) for the [CC BY 4.0 English edition](https://github.com/yaqub0r/al-isabah/releases/tag/public-working-2ffee44d01d9f173ec81f48d4cd6c6faca0a746c)
- [Previous edition binding](../compliance/publication/sabiqah-view.9dfb8cea.json) for the [previous edition](https://github.com/yaqub0r/al-isabah/releases/tag/public-working-9dfb8cea613329917ea9c932baaaef0bb842e966)

Both editions have the same entry coverage. Each contains 12,303 public-working entries. Machine assessment marked 10,011 passed and 2,292 needing attention. The human-review field is `unreviewed` on all 12,303 entries. Readers must retain the actual per-entry findings, source attribution and rights.

Protocol 1.0.0 described biography text but lacked native bindings for each item's source and rights cohort and its corpus-specific review and progress. Version 1.1.0 adds these bindings in its biography profile. This book declaration records which view applies to the issued distribution. A directly importable view package also carries a protocol manifest and its checksummed sections and resources.

## Projecting the release

Use each record's stable `id` and `sourceOrdinal` to identify and order it. Printed numbers may repeat. Keep `title.arabic` and `title.english` apart from the body. Preserve `precedingMaterial`, page references, Arabic and English passages, formula occurrences, machine assessment, human review and unresolved findings. Each entry carries source identity and licensing. Retain the attribution and material exclusions in the public manifest. Use the rights notice for the specific issued edition. The current edition credits OpenITI for the digital Arabic text and licenses Al-Isabah's English translation under CC BY 4.0. The previous edition retains its issued terms. [Scholarly content rights](../SCHOLARLY_CONTENT_RIGHTS.md) · [Book rights matrix](../compliance/rights-matrix.al-isabah.v1.json)

The two Sabiqah editions examined for this adoption present 1,405 additional contextual rows through downstream section materialization. The canonical count covers the 12,303 entry records, including their approved preceding material. A reader combining historical material must identify the provenance and rights of each contributing cohort independently. The binding covers only members of the named book release. A consumer supplies its own edition identity for a mixed corpus, retains that edition for citations, and keys its reader reviews and reading progress to the specific corpus and item. Consumers should describe that assembly as a consumer projection.

## Verify the issued binding

From this checkout, extract the public release ZIP to a local directory. Verify the archive against the checksum published with that release. Run the verifier against the extracted directory with the matching binding.

```sh
python scripts/validate_sabiqah_view.py PATH_TO_EXTRACTED_DISTRIBUTION --binding compliance/publication/sabiqah-view.2ffee44d.json
```

Add `--sabiqah PATH_TO_SABIQAH_CHECKOUT` to verify the exact protocol schema in its pinned Git revision. The verifier applies the book's independent distribution and closure checks before comparing the complete binding. For a new edition, `--propose` prints a candidate binding for book review. Approval of a new release, its contents and any future change to its archive inventory follow the [public distribution contract](architecture/public-distribution.md). The original distribution and previously issued editions remain verifiable using their original manifests.
