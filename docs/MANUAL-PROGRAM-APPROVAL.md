# Manual software program approval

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
