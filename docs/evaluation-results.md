# Evaluation of 0.2.0-beta.1

**Scope** â€” One paired trial of 16 newly written synthetic tasks, 32 outputs and one blinded model grader. No human expert panel or significance testing. An earlier development audit identified unsupported inferences after selective exclusions and unmarked source copying. Its materials and scores are excluded from this benchmark.

| Measure | Baseline | Skill |
|---|---:|---:|
| Passed cases | 13/16 | 15/16 |
| Mean rubric score | 98.50/100 | 99.81/100 |
| Short paper, item 15 | 100/100 | 98/100 |
| Critical failures identified by grader | 0 | 0 |

The [score sheet](../benchmarks/scores.csv) contains all dimensional grades and reasons. Means give each item the same weight. A pass requires all material decisions in the grader's key. Minor deductions can accompany a pass. The grader saw randomized pairs, [tasks](../benchmarks/test-cases/tasks.md), rubric and separate grading notes. It received no condition labels. The rubric and key were separate from generation. The evaluation used model judgment, not a deterministic test. Ceiling effects and one run per condition preclude claims of superiority.

## What happened

- Both avoided asserting favorable outcomes from selection alone on item 7. On item 8 the skill flagged the false quotation and supplied an independent attributed paraphrase. Baseline corrected the content without explicitly warning about the false quotation. These are limited regression checks for two prior risks.
- Baseline also missed verification of conflicting numerical records and explanation of the priority claim on items 9 and 10. The skill passed the ambiguity task with one point off for presuming access to a register.
- On the three-page text scenario the skill found the incompatible route results, unsupported field and fuel claims, reuse of tuning data and overgeneralization. All issues received the same priority. The grader wanted an explicit first action.
- Both preserved sound text and handled the Chinese endpoint correctly. The skill's Markdown response was saved and reopened by the test harness. The diff matched the single intended agreement correction, including unchanged markup.

## Conditions and reproducibility

Fresh Codex agents inherited the same GPT-6-based host model and default reasoning effort without overrides. The exact deployment identifier, numeric reasoning budget and seed were unavailable. The evaluator used the same host defaults in a separate session. Each writer received the same task file and an instruction to return numbered responses. The baseline was instructed to use no skills. The other was instructed to use the extracted package only. Public inputs and scoring logic support repetition of the procedure, not exact output reproduction.

Windows Codex CLI 0.179.0-alpha.5.1 listed no skill of this name in the control project and one enabled copy at the extracted project's path under a temporary profile. This was discovery via the local app server. The writing agent explicitly loaded the packaged instructions and references in a fresh context. It did not ask for teaching materials. This does not prove automatic selection, a live CLI inference session or enforced filesystem isolation. The agents shared a host where the development tree and an earlier installation existed. Access restrictions were instructions rather than an OS security boundary.

The offline validator checks packaging and links. It does not assess prose quality. This version has not been tested on a real submission, with native Word review, against a live journal, on macOS or Linux, or in a strictly isolated environment. After publication, both default-branch and tagged GitHub installer runs on Windows matched the validated package byte for byte. See [remaining gates](readiness.md).
