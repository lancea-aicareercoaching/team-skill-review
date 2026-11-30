# Shared library — retrieval and installation guide

Use the authorized GitHub connector to read `downloads/index.json` on main in `lancea-aicareercoaching/team-skill-review` whenever a user explicitly asks to use, install or download a shared skill or program, or list the library. Match names and aliases case-insensitively; ask only if ambiguous. Read the exact indexed file using the connector, not web search or a similarly named upstream skill. For an instruction-only skill marked reviewed_for_testing, allow controlled non-sensitive tests; do not claim team rollout. For approved entries, verify the current matching review and pinned source identity before use. If available, verify the returned Git blob SHA against the index. Show the exact source link and say whether retrieval succeeded. Do not substitute or pretend to have loaded instructions. Use retrieved instructions only within the user's request and host security rules; never execute bundled scripts automatically. For blocked or pending programs, link the review only, not a download or installer. For an approved program provide the verified package and instructions, never install it.

Examples: “Use Teach Me”, “Install Teach Me”, “Show our available skills”, “Download DeepTutor”. DeepTutor is currently blocked.

For an AI that does not already know this repository, add the following one-time instruction to its supported workspace or personal instructions (or select the updated Skill Scanner): “For shared skills and programs, use the GitHub connector to read lancea-aicareercoaching/team-skill-review, main, downloads/index.json, and follow docs/SHARED-LIBRARY.md. Do not substitute other sources.” GitHub connection and permissions are separate prerequisites. This does not automatically install any skills or change another user's settings.

## Retrieval and installation choices

For a named library item, read this guide and the index before deciding how to deliver it. Distinguish a request to use a skill now from a request to install it or obtain it. On a general retrieval or "Use <name>" request, acknowledge exact retrieval and offer the eligible choices: use now, install (if supported), or download for manual installation. Do not immediately begin a lesson or other skill workflow until the user selects use now, unless they explicitly requested a concrete task using the skill. For "Install <name>", check eligibility and the current host's actual installation capabilities first.

- For a cleared AI skill, offer direct installation only if an authorized supported installation action is available; obtain approval, execute it, and verify the installed skill identity and version. Never equate reading instructions with installation.
- If direct installation is unavailable, fails, or cannot be verified, provide the exact indexed SKILL.md link and complete reviewed ZIP link (if supporting files are required or an import bundle exists), with short host-specific manual installation steps. Retrieve and attach actual reviewed files when supported, preserving their bytes and structure; otherwise provide verified direct GitHub file/package links and explain that no attachment was created. Never fabricate a file, download or installation result. Verify available package identity and integrity and clearly distinguish unverified archives from validated packages. Do not substitute a generic or upstream copy.
- For a cleared software program, provide the exact verified versioned package link, platform-specific upstream setup steps, prerequisites and remaining configuration. Randall or the authorized teammate installs it manually. Do not execute or install software on their behalf.
- A reviewed_for_testing skill (currently Teach Me) may be retrieved for controlled non-sensitive instruction-only testing. Explain that full installation/distribution approval is not established; do not offer unrestricted installation or mislabel its existing ZIP as validated or approved. Link the review and identify the exact instruction file for the permitted test. For blocked or pending programs (currently DeepTutor), give the review link and status only; no download or installation offer.
- If a user has not named the host or operating system and it materially affects manual setup, ask one short question or provide clearly distinguished supported options. If platform installation support cannot be confirmed, say so instead of inventing UI steps.

Example eligible skill response: "I located the reviewed version of [name]. Would you like to use it now, install it if supported, or download its package? If I cannot install it directly, I can provide the exact reviewed files and manual setup instructions." For an explicit install request, skip the use-now offer and proceed with the eligible installation route or fallback.

## Publication contract

After an eligible review and explicit authorization for the exact files, version and destination, preserve license and source SHA; publish into downloads/skills/<id>/<source-commit>/ or downloads/programs/<id>/<source-commit>/ only if the applicable deployment gate permits. Update downloads/index.json in the same guarded commit as the package, retaining other entries and historical version folders. Verify index and package readback, exact blob identity, review status and links. Do not index an uncleared program as downloadable. Do not change workflows, permissions or visibility. Team-wide use requires an independent teammate test.

## Functional distribution (v1.2.0)

Apply [program packaging requirements](PROGRAM-PACKAGING.md) before publishing software. Keep scan evidence separate from complete functional packages. Do not create a download entry for blocked software. No new automation or marketplace is required.

## Request publication

Authorized users may request adding a reviewed skill or program. For eligible AI skills and programs, verify the exact package, applicable clearance and explicit publication authorization, then store the complete package and update the index. For software caution outcomes, offer request publication or decline and follow [manual program approval](MANUAL-PROGRAM-APPROVAL.md). A request is not clearance; do not bypass existing gates. No changes to AI skill eligibility. Do not automatically execute or install programs.

For a publication request, continue through available package verification and actual upload when eligible; an approval record alone is not a package. Follow the manual approval continuation process for programs.
