# Manifest Dev — conditional risk acknowledgment

- Date: 2026-11-30
- Source: https://github.com/doodledood/manifest-dev/commit/10fcc17a274432a871b39fd4b4ec516ea9bf10bb
- Scan: [scan-20261130-manifest-dev-7d3b9e42c1](../../results/scan-20261130-manifest-dev-7d3b9e42c1/report.json)
- Original advisory: Scan coverage incomplete; backend eligibility: blocked.
- Decision: user acknowledges residual risks for isolated non-sensitive evaluation only, subject to all existing publication gates. No public distribution or installation authorization is established.
- Scope and mitigations: isolated environment, minimum permissions, no private AI session histories, sensitive data or production credentials.
- Residual risks: potential HTML injection, session-history access, incomplete dependency inspection, and embedded skill coverage of 12 of 50 eligible files. Some logging and design-analysis warnings have benign contextual explanations; material risks remain unresolved.
- Preparation: pinned source tree retrieved (2,243 blobs, including 16 symbolic links); MIT license verified; no GitHub releases returned. scripts/package-lock.json contains development-only TypeScript and Node type dependencies and platform-specific optional packages; OSV did not recognize a dependency inventory, so vulnerability coverage remains unverified.
- Evidence: workflow jobs completed; 11 CodeQL evidence records matched request and revision. Independent evidence and package SHA-256 verification outstanding.
- Authority: authenticated connector reports repository push access; individual identity endpoint unavailable. No confidential identity or approval details included in this public record.
- Expiry: not specified; finalize before any effective exception, reassess on revision change, new material evidence or revocation.
- Package verification: full archive bytes, link targets and redistribution obligations not fully verified; binary upload route not established.
- Publication: blocked; current policy does not waive missing required checks or material unresolved risks. No package or index update authorized.
