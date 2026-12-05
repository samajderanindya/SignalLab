# SignalLab Repository Audit — Initial M0 Findings
**Date:** 2026-12-06  
**Repository:** https://github.com/samajderanindya/SignalLab  
**Branch audited:** main  
**Audit status:** Preliminary; archive source inspection and dependency/license verification remain open.

## 1. Repository state observed
- Public repository; default branch `main`.
- Repository metadata reports size 1,128 KB and write permission for the connected account.
- Root currently consists of multiple ZIP archives and `.github/workflows/build-apk.yml`; no visible standalone backend, API service, database migrations, web client or deployment configuration was present in the root listing.
- Archives observed:
  - `SignalLab-camera-v1.zip`
  - `SignalLab-camera-v2.zip`
  - `SignalLab-camera-v2-fixed.zip`
  - `SignalLab-live-feed-v4.zip`
  - `SignalLab-live-feed-v4-fixed.zip`
  - `SignalLab-phone-only-builder.zip`
  - `signallab-fixed.zip`
  - `signallab-fixed-v2.zip`

## 2. CI workflow review
The only visible workflow is a manually dispatched Android APK build. It:
1. Checks out the repository.
2. Extracts `SignalLab-camera-v2-fixed.zip` into a temporary `project` directory.
3. Applies source patches to `CameraScannerScreen.kt`, accessibility service resources and `LiveMarketFeed.kt`.
4. Sets up Java 17 and Gradle 9.3.1.
5. Runs `gradle assembleDebug`.
6. Uploads the debug APK.

The workflow hard-codes paths inside the extracted archive and patches source at build time. It is a prototype packaging/build process, not a maintainable source-first CI pipeline. Patching at build time can conceal defects in the checked-in archive and means the resulting APK is not built from an unmodified, reviewed source tree.

## 3. Functional and security observations
- The accessibility service description says it reads visible quote text for SignalLab market analysis and does not place trades.
- Camera/OCR or accessibility extraction may be useful as a personal prototype or research experiment, but should not become ORBIT's commercial market-data backbone. Reliability, provider terms, user privacy, device state and platform policy make it unsuitable as a core licensed data architecture.
- The workflow patches a camera lifecycle call by replacing `runCatching { cameraProvider?.unbindAll() }` with an empty `runCatching { }`. This deserves review: suppressing cleanup can hide lifecycle defects and resource leaks.
- The Kotlin compatibility patch changes `buckets.entries.takeLast(...)` to `buckets.entries.toList().takeLast(...)`. The change is plausible but should live in maintained source, not be injected during CI.
- The workflow uses third-party GitHub Actions by major version tags. Pinning actions to immutable commit SHAs is preferred for supply-chain hardening.
- Debug APK build only; no test, lint, static analysis, dependency/license scan, SBOM, signing/release pipeline or security checks were visible in the workflow inspected.

## 4. What is not yet verified
The ZIP archives are binary source bundles. The repository metadata and workflow were inspected, but the archive contents could not be decoded in this audit pass. Therefore no claim is made yet about:
- Kotlin/Android source quality or build reproducibility.
- Gradle plugin and library versions.
- Dependency vulnerabilities or license compatibility.
- API endpoints, keys, embedded credentials or telemetry.
- Market-data source provenance, terms or rate limits.
- Whether the various ZIP versions contain duplicate, divergent or abandoned code.
- Actual app functionality and runtime behaviour.

## 5. Preliminary disposition
**Do not merge the Android prototype into ORBIT's production architecture yet.** Preserve SignalLab unchanged. ORBIT should be implemented in a separate repository or a clearly isolated codebase. Reuse may be considered only after archive extraction, source review, build reproduction, dependency/SBOM review, secrets scan, license review and data-source review.

## 6. Next audit actions
1. Obtain archive bytes in a local audit workspace and list/extract all ZIPs without executing their contents.
2. Compare source trees and identify the newest coherent baseline.
3. Inspect Gradle files, manifests, permissions, accessibility declarations, camera use, network clients and API endpoints.
4. Search for secrets, trackers, dynamic code loading and unsafe storage.
5. Generate dependency inventory/SBOM and review direct/transitive licenses and known vulnerabilities.
6. Reproduce the APK build without workflow-time source mutation.
7. Document reusable components, defects and a migration decision.

## 7. Audit conclusion
SignalLab is presently an Android prototype repository packaged as ZIP snapshots, with a manually patched debug-build workflow. It is not yet an ORBIT backend or production foundation. The safe path is to preserve it, complete the archive audit, and build ORBIT as a separate cloud-native application.
