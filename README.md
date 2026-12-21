# Academic Manuscript Review

A standalone Codex skill for researchers, graduate students and scientific editors. It helps readers trace a claim to its evidence, decide what needs revision and keep the author's language where it already works.

**0.2.0-beta.2 · Supervised use · [Download beta.2](https://github.com/Abdelhaiben/academic-manuscript-review/releases/download/v0.2.0-beta.2/academic-manuscript-review-0.2.0-beta.2.zip)**

[Install](docs/installation.md) · [Usage](docs/usage.md) · [Evaluation](docs/evaluation-results.md) · [Limitations](docs/limitations.md)

## Edit a sentence or paragraph

Paste the text alone with the skill name for a before-and-after comparison. No journal name or full manuscript is needed. Choose **Detect** for issues only, **Suggest** for specific changes and reasons, **Rewrite** for the final text or **Compare** for the original, revision and explanation.

~~~text
$academic-manuscript-review Rewrite: The instrument performs a calculation of the average voltage.
~~~

Expected output: The instrument calculates the average voltage.

See [passage examples](docs/usage.md). Use this checkout or the beta.2 ZIP for these modes. The earlier published package predates them.

## Review a manuscript

Copy the folder under [skills](skills/academic-manuscript-review/SKILL.md) into your project's `.agents/skills` directory, or extract the standalone ZIP there. Select the skill in Codex and try one of these prompts.

~~~text
$academic-manuscript-review Proofread my abstract. Leave acceptable sentences intact and flag ambiguous claims separately.

$academic-manuscript-review Compare my results section with Table 2. Check denominators, units and uncertainty before suggesting edits.

$academic-manuscript-review Draft a response to reviewer 2. Distinguish completed work from plans in my change log.
~~~

See [installation](docs/installation.md) for GitHub installer prompts, tagged versions, manual setup on Windows, macOS and Linux, safe updates and removal.

## What the skill does

| Reading and review | Revision | Verification and submission |
|---|---|---|
| Explain a manuscript | Proofread language | Check evidence and consistency |
| Critically assess the work | Make minimal academic edits | Assess journal requirements |
| Review structure and logic | Prepare reviewer replies | Run final quality checks |

The workflows support research articles, literature reviews, conference papers and theses across disciplines, with extra checks for computing and engineering. They cover figures, methods, claims, references and the review record. For Word, PDF, Markdown and LaTeX, direct editing and rendering depend on host tools. Text review works without file conversion.

## Minimum necessary intervention

A correct sentence may need no edits. Change wording only for a specific gain. Keep technical labels, voice, qualifications and uncertainty. If a rewrite requires choosing an unsupported interpretation, ask the author. For uncertain scope start with review. The workflow gives reviewers consistent checks, while model outputs and scientific judgments can vary.

See [proofreading](examples/proofreading.md), [minimal revision](examples/minimal-intervention.md), [critical review](examples/critical-review.md) and [journal checks](examples/journal-compliance.md).

## Evidence and limits

In beta.2, all 16 passage prompts met the model-assessed checks in one batch. This was a small trial without a paired baseline. For beta.1, one model-graded paired run on 16 original synthetic tasks yielded 15 passes with the skill and 13 without. The skill missed explicit prioritization on the paper-length item. The small sample, near-ceiling scores and shared host limit interpretation. The beta.1 GitHub installer paths were verified on Windows. Full filesystem isolation and native document editing with this version remain unverified. See the [results](docs/evaluation-results.md), [benchmark protocol](benchmarks/evaluation-protocol.md) and [release checklist](docs/readiness.md).

Use only material you have permission to process. Check venue and institutional AI rules before sharing drafts or reviews. Verify evidence, attribution, identity metadata and disclosures personally. This skill cannot certify scientific correctness or submission readiness.

## Project

The [installable directory](skills/academic-manuscript-review/SKILL.md) contains the complete core workflow. Development tests, grading keys and project documentation stay outside it. Read the [methodology and acknowledgments](docs/methodology.md), [contribution guide](CONTRIBUTING.md) and [changelog](CHANGELOG.md). Cite the version you use with [CITATION.cff](CITATION.cff). Original contributions are offered under the [MIT license](LICENSE) subject to the rights described in the methodology.
