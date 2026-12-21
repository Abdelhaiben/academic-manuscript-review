# Choose the scope

Start with `$academic-manuscript-review` and describe the material, requested depth and output. Include the venue, version and constraints when relevant. Share only authorized content.

## Sentence and paragraph editing

Paste one sentence or short paragraph. No other background is needed. Choose the output you want or leave the mode out for **Compare**.

~~~text
$academic-manuscript-review Detect: Both samples was cooled, they were weighed twice.

$academic-manuscript-review Suggest: We conducted an analysis of the residuals in order to detect drift.

$academic-manuscript-review Rewrite: The array performs the storage of four values.

$academic-manuscript-review Compare: There are two chambers that share a valve.
~~~

- **Detect** identifies the agreement problem and comma splice without editing.
- **Suggest** gives local changes such as “conducted an analysis of” → “analyzed” and explains why the verb is more direct.
- **Rewrite** returns only “The array stores four values.” Well-written passages pass through intact.
- **Compare** shows the original, “Two chambers share a valve.” and a brief reason for leading with the subject. If no change helps, the original appears once with an unchanged verdict.

If a pronoun could refer to two instruments, safe grammar fixes still go ahead. Only the uncertain span gets a question. Rewrite keeps that question inline when necessary. Add “no annotations” to keep the ambiguity verbatim for a separate review.

## Longer work and specialized requests

Full manuscripts retain a review-first workflow. A named task such as checking sources or explaining a theorem takes priority over the passage default.

| Goal | Prompt after the skill name |
|---|---|
| Understanding | Explain my thesis chapter's question, evidence and unresolved assumptions in plain English. |
| Critical review | Assess this paper as a systems reviewer. Locate major validity issues before local edits. |
| Proofreading | Correct definite errors only. Preserve notation and British spelling. |
| Minimal revision | Tighten only sentences that obscure the meaning. Show the reason for each proposed change. |
| Structural revision | Reverse-outline this introduction. Reorder paragraphs while retaining every citation with its claim. |
| Evidence verification | Match the abstract to each figure and table. Identify uncertain values without selecting one. |
| Journal compliance | Compare the short-paper draft with current official instructions for the specified track and year. Cite each rule. |
| Reviewer response | Draft numbered replies from my change log. Separate pending experiments from completed ones. |
| Final quality control | Compare the marked and clean files. List unresolved decisions and checks that could not be performed. |

For an editable file, specify whether you want comments, a tracked copy, a plain diff or an issue list. Ask for an external decision log if comments may be removed. Verify sensitive files and role-specific AI policies before sharing.
