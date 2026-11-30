# Functional program distribution (Skill Scanner V1 v1.2.0)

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
