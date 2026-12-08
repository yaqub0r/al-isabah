# Al-Isabah — successor edition candidate

Prepared under [the book's rights decision](https://github.com/yaqub0r/al-isabah/issues/103).
This package is for release review. The following material-specific terms are
prepared for the successor edition.

## Arabic and source credit

Ibn Hajar al-Asqalani's medieval Arabic wording is public domain. Arabic text
source: OpenITI, JK000533 transcription of *al-Isabah fi Tamyiz al-Sahabah*,
revision 5835c183b8bbf4ea454d5c1be2b168b669403771. The project credits
OpenITI for the machine-readable text. The project cleaned its presentation
and paired it with its English translation.

## English translation

The Al-Isabah project offers its original English translation under
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
This covers the project's translation of the entries, titles, and preceding
material, including translated headings. Commercial copying and adaptation are
permitted. Credit the Al-Isabah project, identify the edition, link to the
license, and indicate any changes. Suggested credit:

> English translation by the Al-Isabah project, *al-Isabah fi Tamyiz al-Sahabah*,
> CC BY 4.0. Arabic text source: OpenITI JK000533, after Ibn Hajar al-Asqalani.

## Scope and specific qualifications

- The translation grant covers rights held by the project. Ordinals 1–1,537
  contain remediated project-authored English. Ordinals 1,538–12,303 are
  recorded as independently authored project English. The former have historical
  witness review in their provenance. The source register identifies no modern
  third-party translation as their public English base.
- OpenITI distributes its source file under CC BY-NC-SA 4.0. Its annotators
  report changes to header levels, inserted blank category headings, and
  checks/corrections to name numbers. The package retains source-derived
  hierarchy, printed numbering and page references. These are edition metadata.
  The project makes no additional grant in any third-party editorial expression
  or applicable database rights. The upstream notice is preserved as provenance.
  The medieval-wording public-domain statement does not classify every heading,
  transition or modern editorial choice as medieval. See the
  [pinned source note](https://github.com/OpenITI/0875AH/blob/5835c183b8bbf4ea454d5c1be2b168b669403771/data/0852IbnHajarCasqalani/0852IbnHajarCasqalani.IsabaFiTamyiz/0852IbnHajarCasqalani.IsabaFiTamyiz.JK000533-ara1.yml).
- The shipped records contain 1,378 structural heading occurrences and 23
  repeated headings used for continuity. Inspect preceding material on ordinal
  1 (opening invocation) and ordinals 6,157, 7,761 and 9,484 (interstitial
  prose) when distinguishing classical wording from editorial transitions.
  These are provenance flags. The review identified no specific third-party
  noncommercial grant required for the project's English at those entries.
- Historical manifestations of the record set were issued under CC BY-NC-SA
  4.0. Their grants remain available. The enclosed checksum-bound archive is
  the previously issued edition. This candidate supplies a separate rights
  decision for the same project translation. Use the outer manifest to determine
  its scope. Software, third-party works, scans and private evidence are outside
  the translation grant. The package makes no new scholarly promotion or review claim.

## Preparing and checking the candidate

Download the original distribution ZIP from the
[pinned book release](https://github.com/yaqub0r/al-isabah/releases/tag/public-working-9dfb8cea613329917ea9c932baaaef0bb842e966).
Run the following from the repository root with the downloaded ZIP path and a
new destination path. The output is a release-review bundle containing this
notice, a material-specific manifest and the original book archive. Current
viewer ingestion still uses its published distribution contract. Publication
and downstream adoption are separate decisions.

    python scripts/prepare_rights_successor.py SOURCE.zip CANDIDATE.zip
