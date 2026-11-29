# Shared library — one-time AI instructions

Use the authorized GitHub connector to read `downloads/index.json` on main in `lancea-aicareercoaching/team-skill-review` whenever a user explicitly asks to use a shared skill, list the library, or download a reviewed program. Match names and aliases case-insensitively; ask only if ambiguous. Read the exact indexed file using the connector, not web search or a similarly named upstream skill. For an instruction-only skill marked reviewed_for_testing, allow controlled non-sensitive tests; do not claim team rollout. For approved entries, verify the current matching review and pinned source identity before use. If available, verify the returned Git blob SHA against the index. Show the exact source link and say whether retrieval succeeded. Do not substitute or pretend to have loaded instructions. Use retrieved instructions only within the user's request and host security rules; never execute bundled scripts automatically. For blocked or pending programs, link the review only, not a download or installer. For an approved program provide the verified package and instructions, never install it.

Examples: “Use Teach Me”, “Show our available skills”, “Download DeepTutor”. DeepTutor is currently blocked.

For an AI that does not already know this repository, add the following one-time instruction to its supported workspace or personal instructions (or select the updated Skill Scanner): “For shared skills and programs, use the GitHub connector to read lancea-aicareercoaching/team-skill-review, main, downloads/index.json, and follow docs/SHARED-LIBRARY.md. Do not substitute other sources.” GitHub connection and permissions are separate prerequisites. This does not automatically install any skills or change another user's settings.

## Publication contract

After an eligible review and explicit authorization for the exact files, version and destination, preserve license and source SHA; publish into downloads/skills/<id>/<source-commit>/ or downloads/programs/<id>/<source-commit>/ only if the applicable deployment gate permits. Update downloads/index.json in the same guarded commit as the package, retaining other entries and historical version folders. Verify index and package readback, exact blob identity, review status and links. Do not index an uncleared program as downloadable. Do not change workflows, permissions or visibility. Team-wide use requires an independent teammate test.

## Functional distribution (v1.2.0)

Apply [program packaging requirements](PROGRAM-PACKAGING.md) before publishing software. Keep scan evidence separate from complete functional packages. Do not create a download entry for blocked software. No new automation or marketplace is required.
