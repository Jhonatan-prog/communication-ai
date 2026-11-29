# Diagnosis — Text overflow after editor import
Applies to any editable poster, card, slide or other visual artifact, whether generated from scratch or reverse-engineered.

## Symptoms and likely causes
A title or label is clipped, extends beyond its page or designated content frame, wraps unexpectedly, or overlaps other elements. Font substitution, different text metrics, unbounded text boxes, reflow or wrong position/scale can cause this even when the source preview looked correct.

## Resolution
Read actual editor page and text geometry; compare with intended inset content frame. Preserve wording, color, hierarchy and typeface where feasible. Adjust only the affected box, size and position; inspect rendered glyphs including accents and descenders. Verify no unintended wraps or overlap. Retest after edits. Treat inability to inspect a render as UNVERIFIED, not visual pass.

## Reference regression (La Barquereña)
The imported title had a 1322 px box on a 1122 px page and x=-135. The user approved a title-only correction; saved box x=85, y=156, width=935, height=120, font size 100 px. Structured read-back confirms containment inside its original frame. Actual rendered appearance was not independently inspected; the case is a structural correction, not proof of complete visual QA. These numerical values are case evidence, not defaults for other designs.
