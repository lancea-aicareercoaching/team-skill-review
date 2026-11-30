# Functional program distribution (Skill Scanner V1 v1.2.0)

## Plain-language publication results

For routine publication responses, use at most 100 words plus links. Show program name, actual upload status (Published, Not uploaded, or In progress only if a real job is running), installation recommendation, one plain-language reason if unsuccessful, and the available next action or verified download link. Distinguish the original developer's download from a shared GitHub package. Mention material security warnings in one concise sentence. Keep checksums, file inventories, index details, authorization records and technical verification steps in detailed evidence, available on request. Do not use jargon such as advisory source publication, upstream reference, backend eligibility, or artifact provenance in routine user-facing text. Never imply publication succeeded before verifying readback. This changes presentation only; all verification and security requirements remain unchanged.

## User-authorized advisory source publication (authoritative)

For a verified terminal software scan, the security recommendation and backend eligibility are advisory for **source snapshot distribution**, not an automatic refusal to publish source. An authorized user may explicitly choose Publish to shared GitHub despite unresolved findings or incomplete configured coverage. Do not require a separate manual review or repeat risk acknowledgment. This does not grant company security approval or installation authorization.

For an uncleared program, publish the actual complete pinned upstream source archive (not merely a link) under `downloads/advisory-programs/<program-id>/<source-commit>/`, with original license/notices, original setup documentation, and a README labeled **UNAPPROVED SOURCE — security findings remain** containing exact source SHA, original report and run links, scanner recommendation, raw eligibility, principal warnings, archive SHA-256 and isolated-evaluation precautions. Preserve the original raw scan and existing approved index unchanged. Verify exact archive provenance, completeness, integrity, redistribution rights, absence of exposed credentials/private data and public destination authorization; never execute candidate code or include unverified executable installers, generated binaries or external dependencies. Do not distribute known malicious payloads. Do not call an archive an installer. If archive acquisition or upload is unsupported, report the exact tool limitation and offer the pinned upstream source; never claim a reference is a published package.

Record advisory downloads separately in `downloads/advisory-index.json` with name, source SHA, report path, archive path, checksum and status `unapproved_source`. Preserve existing records. Publish archive and metadata consistently, verify readback and actual bytes before claiming publication; provide the actual shared GitHub download link. For a retrieval request, check the approved index and advisory index, identify the exact version, and clearly distinguish advisory source from approved software. No extra review prompt, scanner change, installation, automation, or permissions change. One explicit authorization for exact files and public destination is sufficient if not already provided. This section supersedes older prohibitions on distributing uncleared **source snapshots only**; approved package and AI skill gates remain unchanged. Reference-only publication remains a fallback, not a substitute for successful source upload.

Publish only an exact reviewed revision with recorded clearance, permitted backend eligibility and explicit approval. A completed scan alone does not authorize distribution. For caution outcomes, offer the user the choice to request publication or decline. Follow [manual program approval](MANUAL-PROGRAM-APPROVAL.md); this process does not itself override existing publication gates.

## Package layout

Use downloads/programs/<program-id>/<source-commit>/ for cleared packages only. Include:
- Complete reviewed source, preserving paths and original bytes, runtime assets, dependency manifests and lockfiles, configuration templates and original setup documentation.
- Original license and notices.
- Official versioned installers only when their exact artifact identity, source correspondence, trusted checksums/signatures and applicable binary/runtime security review have been verified.
- README.md with platform requirements, setup steps, remaining configuration, concise review status and provenance; SHA256SUMS.txt for the distributed artifacts.

Keep raw findings in scans/results/ and scans/reviews/. Do not include raw review reports in application archives, suppress material precautions, or mark a source archive as an installer. Do not claim runtime testing without evidence. Do not execute or install programs on behalf of the team.

Update downloads/index.json atomically with the verified package; retain existing entries and historic versions. Verify readback, artifact integrity, redistribution rights and review links. Use authorized release assets for large binaries only if supported and verified. Do not change scan workflows or introduce automation.

## Current DeepTutor status

The exact scanned revision 122cd9846e692fe8e5637815a626e906d4f7dc9c remains blocked for publication. The [review](../scans/reviews/deeptutor/) is evidence only, not an application. No source or installers have been distributed. Once cleared, prepare a versioned package following the rules above. The official upstream README advertises desktop installers, but the source scan did not verify those binaries or runtime dependencies. No substitute latest-version package is permitted.

## Publication continuation

After user acknowledgment, follow the preparation and verification sequence in [manual program approval](MANUAL-PROGRAM-APPROVAL.md#continue-after-the-users-decision-v140). Complete available checks before returning a blocker. Eligibility, artifact integrity and explicit public distribution authorization remain required.

## Cloud publisher migration

Use GitHub Releases for verified source ZIP assets rather than transferring large archives through chat. Publication is explicitly user-authorized and independent of installation approval. Findings and incomplete coverage alone are warnings, not distribution blockers. Preserve source identity, license, integrity, public distribution authorization and checks for exposed secrets and known malicious payloads. Never execute candidate code. Keep the advisory index separate from approved packages. Do not claim the cloud route is operational until its workflow and an actual release asset have been verified.
