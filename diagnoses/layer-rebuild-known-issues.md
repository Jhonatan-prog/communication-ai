# Recurring layer reconstruction problems
- Dirty cutout despite true PNG alpha: inspect semantic content, not just file metrics.
- Eroded masks / white gaps: trace visible subject silhouette; preserve interiors and original intentional negative space; inspect on contrasting backgrounds.
- Blur revealed when moving isolated object: reconstruct hidden backing with sharp context-appropriate texture, inspect with foreground hidden, check seams and duplicates.
- Hidden pixels cannot be recovered exactly from flat artwork: label source-derived versus synthesized content.
- Structural editability is not visual validity: require actual visual checks as well as independent editable elements. 
- Repair only affected mask/backing, rerun QA, keep other approved content unchanged.

- Text overflow after import: font substitution, text metrics or reflow may change bounds; validate actual page/frame containment and rendered typography before approval.
