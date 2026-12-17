# Copyright, Licensing, and Commercial Use

This guide is a production checklist, not legal advice. Laws and platform terms vary by jurisdiction and can change.

## Asset categories to audit

- Still images and illustrations
- Stock footage and archival video
- Music composition and sound recording
- Sound effects and ambience
- Fonts and typography
- Icons, templates, transitions, LUTs
- 3D models, textures, HDRIs, rigs, plugins
- Game assets, maps, screenshots, and UI
- AI-generated images, video, music, and voices
- User-supplied media containing third-party material

## Verify the exact asset

For each asset, record:
1. Creator / rights holder, if known
2. Original source URL
3. Exact asset page
4. License name and version
5. Date checked
6. Commercial use permitted?
7. Modification permitted?
8. Synchronization / incorporation into video permitted?
9. Attribution required?
10. Redistribution / standalone resale restricted?
11. Editorial-only, territory, term, or platform restrictions?
12. Model/property release or consent needed?
13. Evidence saved (license page, receipt, permission email, terms snapshot)

Do not rely only on a platform's home page or a search-result snippet.

## Status labels

| Status | Meaning | Commercial export |
|---|---|---|
| `VERIFIED_FOR_INTENDED_USE` | Exact terms reviewed for the planned use | May proceed subject to all conditions |
| `ATTRIBUTION_REQUIRED` | Use permitted if credit requirements are met | Proceed only with correct attribution |
| `EDITORIAL_ONLY` | License restricts use to qualifying editorial contexts | Block from ads/promotional use |
| `PERSONAL_ONLY` | Personal/noncommercial permission only | Block |
| `RESTRICTED` | Conditions require additional permission or limits | Block until resolved |
| `EXPIRED_OR_SUBSCRIPTION_DEPENDENT` | Rights depend on an active plan or term | Re-check before publishing |
| `UNKNOWN_BLOCKED` | Evidence is missing or ambiguous | Block |
| `USER_ORIGINAL_PENDING_CONFIRMATION` | User supplied it but ownership/permissions are not confirmed | Confirm rights before use |

## Special cases

### Creative Commons
Check the exact CC license:
- BY: attribution required.
- SA: adaptations may need the same or compatible license.
- NC: noncommercial restriction; not suitable for commercial monetization without separate permission.
- ND: no derivatives; editing, adaptation, or synchronization may be restricted.
Also check whether the asset page correctly identifies the rights holder and whether third-party elements are excluded.

### Public domain
Verify the jurisdiction, work, creator/death date or official public-domain statement, and any separate rights in scans, recordings, performances, or trademarks. "Old" does not automatically mean public domain.

### Stock platforms
Check the individual asset and platform terms for commercial use, redistribution, model/property releases, editorial restrictions, and prohibited uses. "Free" and "royalty-free" do not mean unrestricted.

### Music and sound
A music track can involve separate rights in the composition and the recording. Confirm synchronization and platform use. Check Content ID or claim policies, attribution, and whether the license remains valid after subscription cancellation.

### AI-generated assets
Review the provider's current terms for the exact plan/model and date. Check input rights, output restrictions, commercial permission, prohibited content, voice/likeness consent, and any third-party model conditions. Do not promise exclusivity, copyright ownership, or copyright-free status.

### Fonts, models, plugins, and templates
A font license may differ between desktop embedding, web use, app distribution, and video use. A 3D asset license may restrict redistribution of the source file even when rendered video is allowed. Check each component.

### User-provided content
Do not assume upload equals ownership. Ask whether the user created it or has permission to use it if the answer affects commercial use.

## YouTube and platform monetization

Copyright permission and monetization eligibility are separate:
- A properly licensed video may still be rejected under reused/repetitious/low-value content policies.
- A video may avoid a copyright claim yet still have other monetization problems.
- Review current platform policies before publishing.
- Never guarantee monetization, no claims, or no takedowns.

## Evidence and credits

Store license URLs, receipts, permission records, and attribution text in `rights/`. Use `templates/asset-manifest.csv`. If rights are uncertain, replace the asset with original work or a clearly permitted alternative.
