# Contributing

Use synthetic examples you have permission to share. Never attach a manuscript, review report, private correspondence, credentials or course files. Include the mode, expected behavior, smallest reproducing passage, observed behavior and any consequential meaning change. Remove identifying metadata.

For a proposed change explain the failure, add a counterexample where the old behavior was correct and keep answer keys outside model inputs. Test the skill folder by itself. Run `python tools/validate.py` with Python 3.10 or newer. Pass a skill ZIP as the optional final argument to compare its file list and bytes. Use the [evaluation protocol](benchmarks/evaluation-protocol.md) for behavior changes.

Contribute only work you can offer under the [MIT license](LICENSE). Identify third-party dependencies and permissions before inclusion. Disclose relevant AI assistance and how you checked the contribution. A maintainer should review meaning, scope, confidentiality and regressions before merging.
