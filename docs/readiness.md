# Release checklist

Public beta 0.2.0-beta.2 is intended for supervised testing. The checks below remain open for stable release.

## Completed locally

- [x] Separate installable directory, complete internal links and standalone license notice.
- [x] New synthetic examples and test inputs with separate grading notes.
- [x] Skill creator validation, metadata parsing, local link checks and byte comparison of the skill ZIP.
- [x] Windows ZIP extraction and discovery under a temporary Codex profile with a negative control.
- [x] Explicit invocation from the extracted package and a paired synthetic trial.
- [x] Check both prior integrity failures with new prompts and retain limitations in the report.
- [x] Review distributable files for private paths, identifying data and reliance on private materials.

## Outstanding checks before stable release

- [ ] Owner confirms rights to all original contributions, the proposed MIT license, attribution and release scope. Exclude anything unresolved.
- [ ] In a separate machine or access-controlled environment with no private files, prior installation, mounted development tree or prior context, repeat discovery, invocation and all nine workflows from the ZIP alone. Give the tester only the public inputs. Verify the structured report, selective editing, ambiguous claims, and an actual saved document diff. Record settings and failures. Stop if private sources are requested.
- [x] Retested prioritization on the earlier short paper. The revision named a first action. Broader validation remains open.
- [x] Beta.2 approved for public preview.

## Distribution follow-up

- [x] Verified both beta.1 installer routes in separate temporary directories on Windows. Both matched all 12 local files. Both downloaded ZIPs and the checksum file matched their local copies.
- [ ] Test additional operating systems and native document workflows before making support claims.
