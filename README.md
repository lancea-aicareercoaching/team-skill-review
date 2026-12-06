# Team Skill Review

Shared cloud security scanning and reviewed source library for AI Career Coaching.

## Start here

Use **Skill Scanner V1 (v1.4.13)** in ChatGPT or import the same package into Claude. Obtain the current package from the team maintainer. Connect GitHub with authorized access; submitting scans requires write capability.

1. Select Skill Scanner V1 and enter `Scan [GitHub URL]`.
2. Keep the scan ID and return to check the result when the cloud workflow finishes.
3. Read the recommendation and coverage limitations, then choose an eligible retrieval or download option.

No terminal or automatic candidate installation is required.

| Resource | Link |
| --- | --- |
| Team SOP | [Scanner setup and walkthrough](https://docs.google.com/document/d/1xFXqhU2k-c5-RtBHS5sepS4xwrqc4kCPl8Olyiv_j6I/edit) |
| AI skills | [Shared skill index](downloads/index.json) |
| Software source downloads | [Advisory library](downloads/advisory-index.json) · [Releases](https://github.com/lancea-aicareercoaching/team-skill-review/releases) |
| Scan reports | [Results](scans/results/) |
| Cloud scan activity | [Actions](https://github.com/lancea-aicareercoaching/team-skill-review/actions) |
| Retrieval instructions | [Shared library guide](docs/SHARED-LIBRARY.md) |

## Reviewed examples

| Item | Type | Status and links |
| --- | --- | --- |
| Teach Me | AI skill | Controlled team testing only: [reviewed files](downloads/skills/teach-me/10fcc17a274432a871b39fd4b4ec516ea9bf10bb/) · [usage guide](docs/TEACH-ME-GUIDE.md) |
| DeepTutor | Software | Proceed with caution: [report](scans/results/scan-20261201-deeptutor-7a3f92c6b8/report.json) · [published source](https://github.com/lancea-aicareercoaching/team-skill-review/releases/tag/advisory-hkuds-deeptutor-122cd9846e692fe8e5637815a626e906d4f7dc9c) |
| Black | Software | Proceed with caution: [report](scans/results/scan-20261201-black-573c81eb-a6d9/report.json) · [published source](https://github.com/lancea-aicareercoaching/team-skill-review/releases/tag/advisory-psf-black-573c81eb4628d376165c6c4f6e2893801c150d0f) |

Published advisory source is security-reviewed source, not cleared for deployment. Review the exact pinned version and unresolved findings before deciding on manual setup. Static checks are not proof of safety.

## Understand the result

AI skills use NVIDIA SkillSpector. Software reviews use CodeQL, OSV and bounded SkillSpector inspection of embedded skills.

| Recommendation | Meaning |
| --- | --- |
| Okay to install | Evidence supports suitability within the inspected scope. |
| Okay to install with caution | Follow the stated conditions and verified limitations. |
| Proceed with caution | Material uncertainty remains; not deployment clearance. |
| Do not install | Evidence does not support installation. |

Recommendation, deployment clearance and source publication eligibility are separate. Never automatically install programs.

## Maintainer reference

- [Skill scan protocol](docs/CHAT-SCAN-PROTOCOL.md)
- [Program scan protocol](docs/PROGRAM-SCAN-PROTOCOL.md)
- [Cloud publisher protocol](docs/CLOUD-PUBLISHER-PROTOCOL.md)
- [Program packaging](docs/PROGRAM-PACKAGING.md)
- [Manual program approval](docs/MANUAL-PROGRAM-APPROVAL.md)

| Directory | Purpose |
| --- | --- |
| [downloads/](downloads/) | Reviewed sources and library indexes |
| [scans/](scans/) | Requests, cache, results and evidence |
| [docs/](docs/) | Technical documentation |
| [archive/](archive/) | Historical records and retired packages |
| `.github/workflows/` | Active cloud workflows |

Keep functional paths, reports, licenses and checksums intact. The repository is public: never submit private client data, secrets or confidential source. ChatGPT scanning and Claude library retrieval have been tested by the maintainer; independent teammate use and Claude scan submission remain unverified. Installed skill packages do not synchronize automatically.

Historical layout migration: [pre-migration commit](https://github.com/lancea-aicareercoaching/team-skill-review/tree/b02d9eaddb79edbd626ed1da0fb4a39229d91d6c). Use the current package rather than archived versions.
