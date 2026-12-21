# Install and verify

This is a standalone Codex skill. Use one installation method. No course files, scripts, Python environment or network connection to a source library are needed for the writing instructions. Codex itself may require connectivity.

## Local beta.2 candidate

For the new passage modes, use the supplied `academic-manuscript-review-0.2.0-beta.2.zip` or the skill directory in this checkout. Follow the same extraction steps below. The GitHub prompts describe the earlier published version until the candidate is released.

## Published beta.1

Download the skill asset named `academic-manuscript-review-0.2.0-beta.1.zip` from the [beta release](https://github.com/Abdelhaiben/academic-manuscript-review/releases/tag/v0.2.0-beta.1) or use the supplied local ZIP. Extract it with your file manager. Inspect the instructions before installing. Copy the one folder named `academic-manuscript-review` into the desired location below. Its immediate children must include `SKILL.md`, `references`, `assets` and `agents`. Avoid an extra nested directory.

| Scope | Windows | macOS and Linux |
|---|---|---|
| Current project | `.agents\skills` under the project root | `.agents/skills` under the project root |
| Personal | `%USERPROFILE%\.agents\skills` | `~/.agents/skills` |

Create missing folders. In Explorer paste the personal path into the address bar. On macOS use Finder's Go to Folder. In a Linux file manager show hidden folders if necessary. For a manual install from a source checkout or GitHub source archive, copy only [the skill folder](../skills/academic-manuscript-review/SKILL.md) and its contents from under `skills/`.

## GitHub and tagged installation

These prompts require a published repository. The tag prompt also requires the indicated tag. In Codex with the installer available, send one request. For the current default branch:

~~~text
$skill-installer Install skills/academic-manuscript-review from Abdelhaiben/academic-manuscript-review.
~~~

For a pinned release:

~~~text
$skill-installer Install https://github.com/Abdelhaiben/academic-manuscript-review/tree/v0.2.0-beta.1/skills/academic-manuscript-review
~~~

The installer can use its own Codex skills directory. Record the actual destination it reports. Do not add a second manual copy. If the installer is unavailable, choose the tag on GitHub and copy the same subfolder from that version.

## Verify, update and remove

In Codex CLI or the IDE extension, type `$` or use `/skills` and select the skill. Restart Codex if discovery has not refreshed. Check the location when duplicate names appear. Try:

~~~text
$academic-manuscript-review Proofread only: The receiver sampled both channels at 2 kHz.
~~~

Expect the sentence to stay unchanged. For a deeper check, ask for an evidence review of two conflicting measurements and confirm both locations are reported.

To update, locate the active folder, back up local changes outside all scanned skill directories and stage the new folder separately. Move the old copy outside discovery before installing the replacement. Do not merge versions. Repeat verification and restore the backup if needed. To uninstall, move only this skill's folder outside discovery and refresh. Check for remaining duplicates.

## Verified conventions and test scope

See OpenAI's [skills guide](https://learn.chatgpt.com/docs/build-skills), [installer instructions](https://github.com/openai/skills/blob/main/skills/.system/skill-installer/SKILL.md) and [installer implementation](https://github.com/openai/skills/blob/main/skills/.system/skill-installer/scripts/install-skill-from-github.py) for discovery, repository paths and Git references. These instructions describe documented conventions. See [actual tests](evaluation-results.md) for what was run. No other agent platform is claimed compatible.
