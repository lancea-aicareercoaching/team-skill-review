# Manual software program approval

## User-authorized advisory source publication (authoritative)

For a verified terminal software scan, the security recommendation and backend eligibility are advisory for **source snapshot distribution**, not an automatic refusal to publish source. An authorized user may explicitly choose Publish to shared GitHub despite unresolved findings or incomplete configured coverage. Do not require a separate manual review or repeat risk acknowledgment. This does not grant company security approval or installation authorization.

For an uncleared program, publish the actual complete pinned upstream source archive (not merely a link) under `downloads/advisory-programs/<program-id>/<source-commit>/`, with original license/notices, original setup documentation, and a README labeled **UNAPPROVED SOURCE — security findings remain** containing exact source SHA, original report and run links, scanner recommendation, raw eligibility, principal warnings, archive SHA-256 and isolated-evaluation precautions. Preserve the original raw scan and existing approved index unchanged. Verify exact archive provenance, completeness, integrity, redistribution rights, absence of exposed credentials/private data and public destination authorization; never execute candidate code or include unverified executable installers, generated binaries or external dependencies. Do not distribute known malicious payloads. Do not call an archive an installer. If archive acquisition or upload is unsupported, report the exact tool limitation and offer the pinned upstream source; never claim a reference is a published package.

Record advisory downloads separately in `downloads/advisory-index.json` with name, source SHA, report path, archive path, checksum and status `unapproved_source`. Preserve existing records. Publish archive and metadata consistently, verify readback and actual bytes before claiming publication; provide the actual shared GitHub download link. For a retrieval request, check the approved index and advisory index, identify the exact version, and clearly distinguish advisory source from approved software. No extra review prompt, scanner change, installation, automation, or permissions change. One explicit authorization for exact files and public destination is sufficient if not already provided. This section supersedes older prohibitions on distributing uncleared **source snapshots only**; approved package and AI skill gates remain unchanged. Reference-only publication remains a fallback, not a substitute for successful source upload.

Status: documented team publication process. A requesting team member with verified repository write access may explicitly authorize publication of an eligible package and acknowledge residual risks for the stated scope; no separate approval from Randall is required for routine library publication. This document does not itself override the current scanner gate or grant authority over other users' systems.

## Scope

Apply to every software program and exact immutable source revision, not AI skills. Reuse matching completed scan evidence; do not rescan merely because findings exist. Separate the scanner's technical result, contextual security assessment, business risk acceptance, and package publication.

## Decision process

1. Complete and verify the configured scan and review. Record the report, revision, coverage, potentially material findings, known exposure, false positives supported by evidence, and unresolved uncertainties.
2. For clean or evidenced nonblocking findings, use normal clearance and publication approval. For unresolved findings, present the requesting authorized team member with a manual risk-acceptance choice. Popularity or a user's assurance is context, not evidence of safety.
3. Keep confirmed serious applicable risks, incomplete required checks, unverifiable artifact provenance, or absent redistribution rights blocked. Do not use an exception to conceal findings or waive artifact integrity.
4. The requesting team member must explicitly acknowledge the specified residual risks, scope, mitigations, expiry/review date and intended audience. Verify authenticated repository write access and record the user's decision. Separate Randall approval is not required for routine library publication; approval to publish is not a claim of technical clearance or consent to install on another person's system. Public redistribution needs explicit approval for public exposure, not merely internal testing. Prefer isolated evaluation with non-sensitive data, least privilege and no production credentials where uncertainty remains.
5. Before any exception-based distribution, obtain an approved policy change establishing a supported exception route in the scanner and library; until then the existing backend and skill publication gates remain binding. Record any authorized exception separately from immutable raw reports. Never relabel a blocked scan as clean.
6. Verify exact artifact identity, license, dependency/runtime scope, checksums and applicable installer provenance as required by PROGRAM-PACKAGING.md. Obtain the requesting user's explicit publication authorization for exact files and destination; this may be recorded together with their risk acknowledgment in one decision. No automatic installation, new automation or permission changes.
7. Reassess on version changes, expiry, new material security evidence or revoked approval. Preserve prior decisions and prevent expired or revoked exceptions from being presented as approved.

## Decision record template

- Program and source repository:
- Exact source SHA and artifact SHA-256:
- Scan request ID and report link:
- Original scanner verdict and backend eligibility:
- Findings, evidence-supported dispositions and residual risks:
- Intended use, audience and distribution destination:
- Required mitigations and restrictions:
- Requesting authorized team member, verified access, approval evidence and date:
- Expiry/review date and revocation conditions:
- Package verification and redistribution rights:
- Explicit publication approval for exact files and destination:
- Decision: pending / declined / accepted for specified scope
- Publication gate status (separate):

Store only non-sensitive decision summaries in this public repository; keep confidential approval evidence in an authorized internal location. Pending decisions are not download authorization. DeepTutor's existing blocked status is unchanged. No exception has been approved by this document.

## Continue after the user's decision (v1.4.0)

A recorded acknowledgment is an intermediate step, not a completed publication. In the same turn, perform all available read-only checks: resolve exact source and scan identity, inspect upstream license and notices, inventory required files, check archive/release provenance and redistribution rights, evaluate remaining material findings, and determine supported upload methods. Do not execute candidate code. Prepare an artifact manifest and compute hashes when exact bytes are available. Consolidate any genuinely missing user decisions into one request, including public distribution scope (this repository is public) and expiry. Do not ask again for information already recorded.

The automated scan verdict is immutable. A separate manual publication determination may recognize evidence-supported false positives or verified nonblocking residual risks, but must not waive confirmed serious applicable risks, missing required checks, material unresolved risk, unverified artifacts or redistribution restrictions. A bounded configured scan's scope must be stated accurately. A manual risk acknowledgment alone is not a publication determination. Where a blocked backend result cannot be reconciled with the applicable gate, do not publish; report the exact unmet condition and completed preparation. Do not claim an exception is enabled by documentation alone.

For eligible packages, obtain explicit authorization for exact files and public destination, then actually upload the complete versioned package, update the index in a guarded commit, verify readback and provide the download link and setup instructions. Do not stop after saving an approval record. If upload is unsupported or fails, report the specific tool limitation and any verified prepared artifacts. No new scanning or automated installation.
