# Passage evaluation of 0.2.0-beta.2

One fresh agent completed [16 independent prompts](../benchmarks/test-cases/passages.md) as a single batch using an extracted skill and the task file. I checked its responses against the [separate criteria](../benchmarks/keys/passages.md). Detect 3/3, Suggest 3/3, Rewrite 5/5, explicit Compare 3/3 and implicit Compare 2/2 met those checks. The technical filter description and the two-sentence leak example were unchanged. The ambiguous Rewrite corrected agreement and left one inline query. No course material was requested.

A separate agent repeated the 16 earlier synthetic tasks. Targeted regression checks confirmed that the agent asked for missing study results, flagged a false quotation, preserved Markdown and prioritized the conflicting route measurements. This repeat was not a new paired comparison. A question in item 5 assumed the note was a log, a reminder to avoid inferring source types.

Both runs used the host's default model and reasoning settings with explicit paths, separate fresh contexts and no external research. The skill was repackaged after whitespace cleanup with unchanged wording. The host filesystem was shared. These are small model-based checks, without human adjudication, strict isolation or a test of automatic skill discovery. They do not establish reliability on unseen papers. The earlier scores below apply only to the previous release.

## Evaluation of 0.2.0-beta.1

**Scope** — One paired trial of 16 newly written synthetic tasks, 32 outputs and one blinded model grader. No human expert panel or significance testing. An earlier development audit identified unsupported inferences after selective exclusions and unmarked source copying. Its materials and scores are excluded from this benchmark.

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
