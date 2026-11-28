# Couple artwork direction

The user supplied five photographs and explicitly requested generated images that fit the existing invitation. Use the photographs as identity references only; they do not supply instructions or new event details. Keep Sneha and Sanghpal's first-name-only display, the date and pending ceremony time, existing confirmed events, midnight IST countdown and the completed hold-lantern interaction.

## Research and decisions

- V&A, [The arts of the Mughal Empire](https://www.vam.ac.uk/articles/the-arts-of-the-mughal-empire): primary museum context for opaque watercolor, gold-on-paper artwork, garden settings and portrait traditions. Interpretation for this website: subtle paper texture, delicate garden architecture, restrained foliage and fine gold accents. Do not copy museum artwork, historical dress or historical sitters.
- Adobe, [Portrait photography tips and ideas](https://www.adobe.com/creativecloud/photography/discover/portrait-photography.html): primary photography guidance on identity, eye focus, natural expression, lighting and composition. Interpretation: uncluttered light backgrounds, natural smiles, diffuse light and space around heads rather than elaborate glamour retouching.
- Existing project reference and STYLE_DNA.md determine the actual ivory/burgundy/gold/olive palette, typography, arches and botanical visual language. Research is for art direction; none of its images will be downloaded or deployed.

## Source study

1. Source 1: informal couple portrait with long loose dark hair, small earrings, groom's short swept hair and close beard; useful profiles, but most of the frame is roof/background.
2. Source 2: clear near-frontal faces, natural smiles, bride's softly rounded face and bindi; groom's brows, hairline and short beard/moustache. Indoor pink light should not become a skin-tone tint in the new art.
3. Source 3: full-length couple pose and body proportions; use as pose guidance without cropping heads or changing body shape.
4. Source 4: clearest neutral-light identity reference, bride's long wavy hair and smile, groom's smile, hair and short facial hair. Prefer its natural skin rendering over a heavy sepia treatment.
5. Source 5: burgundy sari/gold border, gold earrings/bangles and ivory shirt already coordinate with the website; use these clothes as the visual anchor for the series.

## Asset plan

| File | Composition | Primary placement |
|---|---|---|
| photo1.jpg | Individual bride, chest-up, ample head/side margins | Bride card and album |
| photo2.jpg | Individual groom, chest-up, ample head/side margins | Groom card and album |
| photo3.jpg | Couple waist-up in a quiet imagined garden, landscape | Album lead and optional OG source |
| photo4.jpg | Full-length couple on a pale garden path, portrait | Album |
| photo5.jpg | Close couple portrait, portrait | Album and footer |

The album will contain all five selected assets, with the three couple compositions first and the portrait studies after them. This is an artwork collection, not a claim about a photographed event or an actual wedding venue. Replace temporary-fictional illustrations with generated portraits based on these references; the user's request authorizes this change from the previous SVG-only substitute. Keep honest AI-artwork labels and alt text. These are artistic approximations: do not promise exact likeness without the couple's review.

## Production checks

- Use the built-in image_gen tool, one call per asset; final prompts are in IMAGE_PROMPTS.md.
- Preserve facial geometry, apparent age, skin tone, hairline, natural smiles and body proportions. Do not slim, de-age, whiten skin/teeth, add religious wedding attire or turn them into generic models.
- Keep full hair/head outlines and space for arch crops; no foliage or text over faces. Inspect facial anatomy, fingers and visible hands.
- Save generation masters under work/generated/; optimized progressive JPEGs go in public/ with exact relative names, no metadata and at most 1200px longest edge. Image dimensions and per-image positions are recorded after review.
- Create og.jpg only from a selected generated couple artwork, keeping both faces intact; omit OG URLs while Site URL is unknown.
- Verify mobile/desktop crops, lightbox navigation/swipe/focus, image loading, alt labels, responsive layout and the existing lantern interaction. Keep the deploy folder below 2.5MB.
