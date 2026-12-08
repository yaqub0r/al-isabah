# Al-Isabah rights and reuse review

Status of this historical review: **proposal**. The subsequent [edition notice](issue-103-successor-notice.md) records the approved material-specific terms. This review is
owned by the book repository and tracked in [issue #103](https://github.com/yaqub0r/al-isabah/issues/103).
It explains the current edition and prepares the owner's requested direction:
commercial copying and adaptation with attribution for published book content.
Repository software is outside this proposal.

## Current rights by material

| Material | Current position |
| --- | --- |
| Ibn Hajar's underlying medieval wording | The source register identifies the work as public domain. A modern corpus notice does not itself create copyright in those words. |
| Project-owned original English and editorial contributions | The current eligible public edition is issued under CC BY-NC-SA 4.0. The owner wants an attribution-based commercial-use grant; this proposal has not replaced the current grant. |
| Protectable modern editorial contributions or qualifying database rights | Separate rights may apply where they exist. The project cannot license another party's rights merely by removing apparatus, changing its own license, or accepting a risk. |
| Modern paratext and restricted witness expression | Excluded under the existing source and publication controls; no broader reuse is proposed for these materials. |
| Private evidence and software | Outside the public content grant and this proposed content-license change. |

The current [rights notice](../SCHOLARLY_CONTENT_RIGHTS.md) and rights matrix
record this project's release decision. They are not proof that OpenITI owns the
medieval wording or that every element of the source file is copyrightable.
Conversely, the public-domain status of the medieval work does not establish the
status of every contribution in a modern edition or its transcription.

## Exact evidence under review

Reviewed 8 December 2026 against repository commit
`9dfb8cea613329917ea9c932baaaef0bb842e966`.

The Arabic publication base is OpenITI JK000533 at revision
`5835c183b8bbf4ea454d5c1be2b168b669403771`, SHA-256
`bc9db8134c8278973967c91c00324531833f643fc0fb2c8ebe318c9ed4469eea`.
It represents the 1992 Bijawi / Dar al-Jil edition. The source register records
upstream apparatus cleanup; the public projection removes structural markup and
modern paratext. Those facts support excluding identified apparatus, but do not
by themselves establish the rights status of all retained editorial decisions.

| Baseline record | SHA-256 |
| --- | --- |
| `compliance/rights-matrix.al-isabah.v1.json` | `ab0a49f211a38ed40fd498090c3ee02d7a3c0882c12346f9a51d208277601e40` |
| `compliance/source-register.v1.json` | `baaca60488b5e1340f3ac64262085b4b0781e475d52b396b04c5b0fa6b7612d8` |
| `compliance/promotions/available-data.v3.json` | `112f47e222dc12f8f5c681f77c2d93d4218f4f685726502c7d388c7c2d76cc96` |
| `compliance/publication/issue-0100.release-closure.v1.json` | `42e6d6a092fa8495d9f685ee310de3d2d91a0cba24cde5639651e24cd8d34765` |

The Issue #100 closure covers 12,303 source units through ten strict public
proposals. Its promotion manifest expressly retains canonical source, provenance,
and rights limitations, including restricted-witness and historical-rights
limitations. This review does not turn those limitations into either an automatic
commercial prohibition on public-domain words or a finding that the whole issued
corpus is cleared for commercial use.

The source-register review distinguishes the current proposals from old held
artifacts:

| Active scope | Recorded English basis |
| --- | --- |
| Source ordinals 1-1,537; Issue #26 | Retained project-authored English after public-output and honorific checks against the rebuilt OpenITI Arabic. This is the remediated legacy cohort. |
| Source ordinals 1,538-12,303; Issues #70, #80, #82, #84, #86, #85, #91, #96 and #98 | Independently authored project English in strict public projections; restricted witness expression and internal evidence are excluded. |
| Old DKI-based Volume 8 artifacts | Held historical inventory, not an additional active cohort. Issue #98 explicitly supersedes it for completion reporting. |

All ten active proposal identities are recorded as approved for publication.
The register does not identify a protected modern English translation as the
public English base. Its old held artifacts must not be mistaken for proof that
the replacement Volume 8 still publishes that material. The shared question for
a broader grant is the status of retained modern contributions in the Arabic
base, plus the remediated cohort's historical lineage; an aggregate canonical
hold does not establish a defect in every current record. Human-review counts
are not a rights finding or a new publication gate.

Arabic Collections Online's 1905-1907 public-domain facsimile is a different
edition. It provides independent evidence within its recorded role; its status
cannot simply be transferred to the 1992 transcription. No new scan verification,
replacement transcription, or source alignment has been performed by this review.

## Proposed successor decision

The recommended target separates rights by material instead of assigning one
license to every layer. The following wording is proposed for a successor rights
notice, subject to the source-specific review below:

> Original English translation and original editorial contributions owned by the
> Al-Isabah project are available under CC BY 4.0. Commercial copying and
> adaptation are permitted with attribution, a license link, and identification
> of changes. This grant covers only rights the project holds. The underlying
> medieval work is public domain; the project claims no exclusive copyright in
> that wording. Third-party editorial and database rights, where applicable, are
> not licensed by this grant. Exact source and edition provenance remains supplied.

CC BY 4.0 matches the owner's commercial-use and attribution goal for original
contributions. It still has license conditions; it is not a promise that every
possible use is unrestricted. It does not remove an applicable share-alike
obligation on protected third-party expression that a translation actually adapts.

Before applying that proposed grant to an issued package:

1. Record a source-specific conclusion about the retained 1992 transcription:
   identify any protected third-party expression or database right that the
   package relies on, and its permission, public-domain basis, or unresolved
   status. Apparatus removal alone is insufficient evidence either way.
2. Reuse the recorded independent-English evidence for ordinals 1,538-12,303.
   Resolve the remediated Issue #26 cohort's historical lineage to the extent it
   affects the proposed grant, distinguishing project contributions from any
   adaptation of protected third-party expression. Isolate affected records; do
   not repeat translation work merely because the canonical hold is aggregate.
3. Present the resulting exact scope, exclusions and remaining uncertainty to the
   owner for a recorded Al-Isabah decision. Bukhari's separate risk acceptance
   does not authorize this book. Risk acceptance is an operating choice, never a
   waiver of third-party rights or legal clearance for downstream users.
4. If supported and authorized, add a successor rights matrix and publication
   decision, preserve all existing bindings and issued artifacts, validate the
   exact successor package, and use the protected release process. A separate
   publication approval remains required. If affected material needs a different
   source or express permission, hold that scope and identify the concrete work.

No current rights matrix, source byte, translation, release or policy binding is
changed by this proposal. It authorizes neither a successor release nor canonical
promotion. The outstanding review belongs here; downstream viewers should link
the book's decision and describe the current edition accurately.

## Reference basis

- [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) permits commercial
  reuse of licensed contributions with attribution and its other conditions.
- [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) states that
  its conditions do not apply to public-domain elements. Its
  [legal code](https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.en),
  definition 1(i) and section 4, limits the grant to applicable rights the
  licensor can license and addresses database rights where applicable.
- [US Copyright Office Circular 14](https://www.copyright.gov/circs/circ14.pdf)
  distinguishes new original authorship in a derivative edition from preexisting
  public-domain material. This US reference does not determine every jurisdiction
  or every element of the pinned artifact.
- [OpenITI Terms of Use](https://openiti.org/docs/Terms%20of%20Use.html) describe
  corpus licensing and require removal of copyrighted introductions and
  footnotes. They do not establish that the noncommercial notice applies only
  to footnotes, or establish copyright in the medieval work itself.
