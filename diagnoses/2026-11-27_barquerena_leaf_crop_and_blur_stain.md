# Diagnosis — La Barquereña leaf crop and blurred backing
Reported: 27 November 2026. Affected: Canva v3 DAHcIYvfqe0. Status: repaired in v4 draft; strict fidelity review outstanding.

## Symptoms reported by user
- Incorrectly cropped foreground leaves, irregular missing portions and white gaps around foliage and flower.
- Moving the bird reveals a blurred stain where it originally overlapped the tree canopy.

## Likely cause (inspection/inference)
Over-eroded object masks excluded legitimate leaf/petal pixels; backing extraction removed or left unrelated pixels, and low-detail background fill did not match the surrounding canopy. Technical transparency and native-layer counts alone did not detect the defect.

## Required repair
Trace each visible leaf/flower silhouette directly from the exact approved source, keeping interior detail intact and excluding neighboring scenery. Distinguish original cream negative space from artificial holes. Reconstruct the covered backing with sharp context-matched trees (original donor texture or localized generative reconstruction); preserve surrounding photo pixels and never use a broad blur, smears, or flat patches. Hidden pixels are synthesized, not recovered exactly. Keep other approved components untouched.

## Acceptance criteria
Compare masks at 100% and 200%; inspect light/dark/checkerboard backgrounds. Inspect backing-only and recomposed previews. Moving/hiding bird and leaf must reveal plausible intact tree texture without ghost objects, blur, artificial white voids or seams. Verify structure and visually inspect actual moved render where available; discard test changes. Fail or mark UNVERIFIED if evidence is unavailable. Do not publish.

## v4 result (28 November)
New design DAHcP46eIsM. 54 elements (8 text, 27 images, 19 non-media shapes). 26 non-background PNGs passed basic local transparency/margin checks. Bird and foreground leaf movement read back independently; cancelled transaction. Repaired backing uses actual sharp tree texture sampled from source and local texture transfer, not generated recovery of hidden pixels. Local exposed preview shows detailed canopy instead of blurred stain; some repeated textures, seams and approximate leaf boundaries remain. Actual moved Canva render not visually inspected. Visual QA remains QA_FAILED for strict fidelity; user review requested.
