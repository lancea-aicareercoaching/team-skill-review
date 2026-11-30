# Manual software program approval

Status: documented process; risk-acceptance authority and any change to existing publication gates require approval by the company owner or a formally delegated security/risk owner. This document does not override the current scanner gate.

## Scope

Apply to every software program and exact immutable source revision, not AI skills. Reuse matching completed scan evidence; do not rescan merely because findings exist. Separate the scanner's technical result, contextual security assessment, business risk acceptance, and package publication.

## Decision process

1. Complete and verify the configured scan and review. Record the report, revision, coverage, potentially material findings, known exposure, false positives supported by evidence, and unresolved uncertainties.
2. For clean or evidenced nonblocking findings, use normal clearance and publication approval. For unresolved findings, prepare a manual risk-acceptance request for an authorized decision-maker. Popularity or a user's assurance is context, not evidence of safety.
3. Keep confirmed serious applicable risks, incomplete required checks, unverifiable artifact provenance, or absent redistribution rights blocked. Do not use an exception to conceal findings or waive artifact integrity.
4. An authorized company risk owner must explicitly accept the specified residual risks, scope, mitigations, expiry/review date and intended audience. Verify delegation; repository write access is not risk-acceptance authority. Public redistribution needs explicit approval for public exposure, not merely internal testing. Prefer isolated evaluation with non-sensitive data, least privilege and no production credentials where uncertainty remains.
5. Before any exception-based distribution, obtain an approved policy change establishing a supported exception route in the scanner and library; until then the existing backend and skill publication gates remain binding. Record any authorized exception separately from immutable raw reports. Never relabel a blocked scan as clean.
6. Verify exact artifact identity, license, dependency/runtime scope, checksums and applicable installer provenance as required by PROGRAM-PACKAGING.md. Obtain separate publication authorization for exact files and destination. No automatic installation, new automation or permission changes.
7. Reassess on version changes, expiry, new material security evidence or revoked approval. Preserve prior decisions and prevent expired or revoked exceptions from being presented as approved.

## Decision record template

- Program and source repository:
- Exact source SHA and artifact SHA-256:
- Scan request ID and report link:
- Original scanner verdict and backend eligibility:
- Findings, evidence-supported dispositions and residual risks:
- Intended use, audience and distribution destination:
- Required mitigations and restrictions:
- Authorized risk owner, approval evidence and date:
- Expiry/review date and revocation conditions:
- Package verification and redistribution rights:
- Separate publication approval:
- Decision: pending / declined / accepted for specified scope
- Publication gate status (separate):

Store only non-sensitive decision summaries in this public repository; keep confidential approval evidence in an authorized internal location. Pending decisions are not download authorization. DeepTutor's existing blocked status is unchanged. No exception has been approved by this document.
