# Team Skill Review

Shared cloud security scanner and reviewed GitHub skill library.

## Start here — Skill Scanner V1

1. Use the team's current **Skill Scanner V1 (v0.20.1)** package in ChatGPT. If you do not have it, obtain the current package from the team; the old v0.2.1 source in the archive is not the current package.
2. Connect GitHub using an account authorized to create scan requests in this repository and read results.
3. Start a chat, select Skill Scanner V1, and paste a public GitHub link. For example:
   - `Scan this GitHub skill: [link]`
   - `Scan this GitHub program: [link]`
4. Let GitHub Actions run. Return to the chat to retrieve the matching result if it is still running. No local terminal or candidate installation is needed.
5. Read the short recommendation and open the linked report if more detail is needed.

[View scan activity](https://github.com/lancea-aicareercoaching/team-skill-review/actions) · [Skill scan protocol](docs/CHAT-SCAN-PROTOCOL.md) · [Program scan protocol](docs/PROGRAM-SCAN-PROTOCOL.md)

## Understand the result

The scanner distinguishes AI skills from software programs. Skill scans use NVIDIA SkillSpector. Program scans use CodeQL, OSV and bounded SkillSpector inspection of embedded skills. Results describe static evidence, not guaranteed runtime safety.

| Recommendation | Meaning |
| --- | --- |
| Okay to install | Review supports suitability within the inspected scope. |
| Okay to install with caution | Remaining uncertainties are verified nonmaterial; follow stated conditions. |
| Proceed with caution | Material uncertainties remain; this is not clearance to deploy. |
| Do not install | Confirmed material risks, or an assessment that cannot support safe use. |

Repository popularity helps establish credibility but does not override security findings or missing material coverage. Save only cleared, explicitly approved versions for team use. Do not automatically install programs.

## Shared skills and programs

- **Teach Me:** [reviewed source and license](packages/teach-me/), [versioned download](downloads/teach-me-10fcc17a.zip), [usage guide](docs/TEACH-ME-GUIDE.md). Tested in ChatGPT; independent teammate use and Claude compatibility are not yet verified.
- **DeepTutor:** program scanning completed; [latest reviewed test report](.scan-results/scan-20261129-deeptutor-f19c4e82b6/report.json). Recommendation: Proceed with caution. Not a cleared program package.
- This repository is currently public. Read access is available; authenticated write access and organization ownership must be verified separately. Never submit private client data, secrets or confidential source.

## Where things live

| Location | Purpose |
| --- | --- |
| [packages/](packages/) | Reviewed skill source packages |
| [downloads/](downloads/) | Versioned downloads and checksums |
| [scans/](scans/) | One-click access to workflows, requests and results |
| [docs/](docs/) | Organized guides and technical protocols |
| [archive/](archive/) | Retired workflows, old packages, historical tests and review records |
| [reports/](reports/) | Original retained review evidence |
| `.scan-results/` | Matching scan reports and evidence |
| `.scan-requests/`, `.program-requests/`, `.scan-cache/` | Scanner request and reuse records; leave intact |
| `.github/workflows/`, `scripts/`, `tests/` | Active cloud scanner implementation and tests |

Keep the Google Drive knowledge base separate. Preserve licenses and pinned source revisions. Do not delete scan evidence or alter the active workflows as part of routine library maintenance.

**Team setup:** The cloud scanning paths have been tested in ChatGPT. Cross-account use, company ownership transfer and other AI platform compatibility still require verification.
