# Wedding invitation build

- [x] Phase 0: Read AGENTS.md and the nine-page master-prompt PDF; validate available inputs. User explicitly approved a temporary fictional demo and original SVG illustrations in place of missing photos. Create DETAILS.md as the single source of demo content.
- [x] Phase 1: No original photos exist; the user-approved illustration substitution applies. Keep originals/ untouched. Provide a metadata-stripping photo preparation script for future real photos. No fabricated photo files or OG photograph.
- [x] Phase 2: Research a usable invitation reference, view it at full resolution, sample its palette, and write STYLE_DNA.md.
- [x] Phase 3: Map reference design to all fixed features; document deliberate interpretations.
- [x] Phase 4: Build complete, standalone public/index.html.
- [x] Phase 5: Run static, browser and visual checks; patch observed failures and recheck.
- [x] Phase 6: Complete CHECKLIST.md and MATCH_REPORT.md.
- [x] Phase 7: Deliver local file, preview command, verification summary and replacement guidance.

## Section and feature map

| Reference element | Site section | Fixed features |
|---|---|---|
| Printed paper, gilded border, invitation motif | Sealed envelope reveal | 6.1; real button, inert content, focus transfer |
| Cream central Mughal arch, burgundy names, botanical sides | Hero | 6.2; main details, save-the-date, parallax |
| Botanical vignette framing | Two arch portrait plates | 6.3; original fictional SVG heads reused at footer |
| Formal printed date | Inset countdown panel | 6.4; fixed-offset live countdown |
| Vertical invitation hierarchy | Vertical numbered celebration timeline | 6.6; four separate functions in DETAILS order |
| Domed pavilion, cream and gold architectural framing | Venue and abstract map | 6.5; date/time/venue/dress cards, ICS, Maps |
| Garden vignettes and pale arch frame | Three illustrated gallery panels | 6.7; approved temporary illustration substitution; full lightbox |
| Decorative lower garden edge | Closing illustration and footer | 6.8; same SVG heads, names, details, one press-and-hold lantern per the latest user override |
| Gold ornament | Dotted S-curve and translucent plane | 6.9; hero edge kept clear, LUT and clipping |
| Pink blooms, quiet gilded pattern | Rose petals, four-point glitter, candle canvas | 6.10–6.12; no pointer capture |
| Static reference has no recorded motion | Soft staggered entrances | 6.13–6.14; IntersectionObserver and full reduced-motion support |

## Deliberate interpretations

The researched reference is one printed invitation, not a full website or video. Extra required sections inherit its paper, arch, burgundy, botanical and gold vocabulary. The opening timing and scroll transitions are original, not measured from a video. All art is hand-authored SVG and never traces or embeds reference art. Portrait likeness and photographic crop tests are deferred until the user supplies real photos. Delivery stays local in public/, per the project workflow; no remote or hosting registration.

## Opening refinement — 25 November 2026

- [x] Re-read AGENTS.md sections 4 and 11, DETAILS.md, the existing plan and STYLE_DNA.md. Limit the patch to the opening.
- [x] Refine the envelope, wax seal, botanical frame and entrance using the established palette and typography.
- [x] Add restrained hover/press/pointer interactions, a close button, Escape dismissal and a two-button focus trap.
- [x] Verify opening at all five required sizes, mouse/touch/keyboard, early dismissal and reduced motion; rerun static checks.
- [x] Update reports and deliver the revised local file.

Sound is optional in the user request. Keep the opening silent under the existing no-audio hard rule; no audio file was supplied. The close button dismisses the opening into the existing hero.

## Further opening polish — 25 November 2026

- [x] Read the latest details, plan, design palette and prior project rules from Git because AGENTS.md has been removed in the working tree; preserve that user change.
- [x] Add satin ribbon, original wax-rim artwork, embossed paper corners, pointer-following light and a finite sparkle entrance.
- [x] Add an explicit Open invitation button sharing the seal's reveal, and update the focus trap for three controls.
- [x] Verify the revised opening on all required screen sizes and a short phone; touch, keyboard, Close/Escape and reduced motion.
- [x] Update reports and hand off the local file.

## Reapply confirmed details

- [x] Reapply sneha & sanghpal — 1 January 2027 across source, metadata, monograms and visible content; keep time pending and preserve opening design.
- [x] Update data checklist and report; verify relevant states at five widths.

## Screenshot details — 28 November 2026

- [x] Read screenshot, current details and project rules; obtain wedding time, Sangeet date/venue and permission to remove unconfirmed demo details.
- [x] Record exact names, address wording and time formats in DETAILS.md; retain the confirmed 1 January 2027 wedding date and log technical date/Maps derivations.
- [x] Patch metadata, opening, names, venue, events, countdown, calendar and footer; apply screenshot names, then the later request for first names only.
- [x] Verify exact data, three-event ICS, time zones, links, first-name display and existing opening controls.
- [x] Update checklist/report and hand off.

## Sequenced envelope reveal — 28 November 2026

- [x] Re-read project rules, DETAILS.md, plan and design DNA; treat the explicit chime and 300ms reduced-motion request as the latest feature overrides. Wedding data stays unchanged.
- [x] Add three falling wax fragments, a perspective flap and a rising card, followed by the site fade; total 1600ms.
- [x] Add feature-detected 15ms vibration and an opt-in generated chime with a persistent corner mute toggle; no external sound asset.
- [x] Implement a static reduced-motion opening with a 300ms activation fade and preserve Close/Escape/focus/scroll handling.
- [x] Verify sequence timing, fragments, sound/vibration fallbacks, mute persistence, keyboard/touch and all required viewports; run static checks.
- [x] Update reports and hand off.

## Midnight countdown and flip cards — 28 November 2026

- [x] Read the current details, plan, style and data/motion rules; apply the explicit correction that the wedding time is pending.
- [x] Use one fixed-offset countdown target at the start of 1 January 2027 in IST; remove the superseded wedding time from display and calendar.
- [x] Add per-digit flip cards and a one-time gold confetti finish with “Today's the day”; respect reduced motion and tab visibility.
- [x] Verify midnight/zero rollover, time zones, flips, confetti cleanup, calendar and five viewport sizes.
- [x] Update checklist, reports and local handoff.

## Press-and-hold wish lantern — 28 November 2026

- [x] Read the current data, style, plan and project rules; treat the requested single lantern / four-second flight as the replacement for the previous three-lantern click effect.
- [x] Add a visible lantern whose inner glow fills during a 1200ms hold and dims after early release.
- [x] Support captured mouse/touch pointers and holding Space; cancel interrupted holds and prevent repeat launches.
- [x] Animate one lantern upward with sine sway, shrink and fade over 4000ms, then show the requested status and enable another release; respect reduced motion.
- [x] Verify input paths, timing, cancellations, cleanup, repeat release, accessibility and all five required viewports.
- [x] Update reports and hand off the local files.

## Couple artwork from supplied photos — 28 November 2026

- [x] Save and verify the completed lantern work before continuing; inspect all five supplied photos and archive untouched originals.
- [x] Research the visual direction and document the portrait/album plan, identity constraints and image prompts.
- [x] Generate matching bride/groom portraits and three couple artworks from the supplied references; inspect every output for likeness, skin tone, hands and framing.
- [x] Optimize the selected images as public/photo1.jpg through photo5.jpg; integrate the portraits/album and replace temporary-fictional labels with honest AI-artwork labels.
- [x] Preserve names, date/pending time, countdown, envelope and hold-lantern behavior; verify images, responsive crops, lightbox and size/privacy constraints.
- [x] Update reports, save local changes and hand off.

## Vercel production preparation — 29 November 2026

- [x] Read the current source, confirmed details, plan and project rules; verify Vercel static hosting and browser audio requirements from official documentation.
- [x] Remove visible preview/AI captions, add the supplied blessing, confirm 1:35 pm wedding time, and reorder functions to Sangeet, Haldi, Wedding.
- [x] Align every navbar link with its section heading; keep all section links usable on phones.
- [x] Enable chime for first-time visitors while respecting saved mute choices and the browser gesture requirement.
- [x] Optimize JPEG transfer sizes and mobile motion work; preserve artwork framing and all invitation interactions.
- [x] Add Vercel static-output configuration, an upload allowlist and concise deployment instructions.
- [x] Verify source data, calendar/countdown, navigation, sound, mobile layout/loading, throttled scrolling, reduced motion and lantern/gallery interactions.
- [x] Update reports, save local changes and deliver the production files.
