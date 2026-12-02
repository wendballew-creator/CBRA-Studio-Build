# Current canon

This folder holds the CBRA canon the runtime reads by default (Corpus Index v5,
activated 6 November 2026). It is a copy of the author's local canon folder,
`.cbra-runtime/canon/`, committed on 2 December 2026 so the set has a home in
the repository. The files are byte-for-byte the local copies.

## Active (Corpus Index v5)

| File | Date | Status |
|---|---|---|
| `CBRA_Kernel_v13.md` | written 2 Nov, revised 3 Nov 2026 | active, pending the author's review |
| `CBRA_Reconfiguration_Grammar_v3.md` | 6 Nov 2026 | draft for the author's review, listed as active |
| `CBRA_Glossary_v7.md` | 6 Nov 2026 | draft for the author's review, listed as active |
| `CBRA_Incompatibility_Constraints_v3.md` | 6 Nov 2026 | draft for the author's review, listed as active |
| `CBRA_Metamorphic_Probes_v3.md` | 2 Nov 2026 | active |

Companion guide: `CBRA_Conceptual_Grounding_and_Systems_Instructions_v7` (.md
and .docx, 3 Nov 2026).

## Historical, kept beside the active set

`CBRA_Corpus_Index_v4.md` (revised 3 Nov), `CBRA_Reconfiguration_Grammar_v2.md`,
`CBRA_Glossary_v6.md`, `CBRA_Incompatibility_Constraints_v2.md`: the 2 November
set that Index v4 listed. The July 2026 set and older stay in `../corpus/`.

## How the runtime finds it

`serve` and `measure` read `$CBRA_CORPUS_DIR` if set, otherwise `./canon`,
otherwise `./corpus`. Within a folder the runtime takes the last
`CBRA_Corpus_Index*.md` by name, here v5, and reads the files it lists as
active. To keep working from the local folder, set
`CBRA_CORPUS_DIR=.cbra-runtime/canon`.
