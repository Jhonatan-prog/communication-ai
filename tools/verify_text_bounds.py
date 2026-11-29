"""Check reported geometry of native text elements after editor import.

Geometry is not rendered glyph inspection. Grouped/rotated text requires
separate visual review; this check fails closed when geometry is unavailable.
"""
import math


def box(data):
    if not isinstance(data, dict):
        return None
    values = tuple(data.get(k) for k in ('left', 'top', 'width', 'height'))
    if any(isinstance(v, bool) or not isinstance(v, (int, float))
           or not math.isfinite(v) for v in values):
        return None
    if values[2] <= 0 or values[3] <= 0:
        return None
    return values


def within(inner, outer, tolerance=0.5):
    x, y, w, h = inner
    a, b, c, d = outer
    return (x >= a - tolerance and y >= b - tolerance
            and x + w <= a + c + tolerance
            and y + h <= b + d + tolerance)


def check_text_bounds(pages, expectations):
    """Check page boundaries and optional per-element intended content frames.

    text_frames maps full Canva locator IDs to inset content rectangles in
    page pixels: left, top, width, height. Frame padding must already be
    subtracted. No hard-coded canvas size, wording, or font is assumed.
    """
    findings = []
    frames = expectations.get('text_frames', {})
    if not isinstance(frames, dict):
        return ['invalid_text_frames']
    seen = set()
    for index, page in enumerate(pages, 1):
        dims = page.get('dimensions') or {}
        canvas = box({'left': 0, 'top': 0, 'width': dims.get('width'),
                      'height': dims.get('height')})
        for element in page.get('elements', []):
            if element.get('type') == 'group':
                # Nested transforms are not established by this validator.
                findings.append(f'group_geometry_requires_review: page {index}')
                continue
            if element.get('type') != 'text':
                continue
            locator = element.get('locator_id') or element.get('id')
            label = locator or f'page {index} unknown text'
            if locator:
                seen.add(locator)
            geometry = box(element)
            if canvas is None or geometry is None:
                findings.append('text_geometry_unverified: ' + label)
                continue
            if element.get('rotation', 0) != 0:
                findings.append('rotated_text_geometry_requires_review: ' + label)
                continue
            if not within(geometry, canvas):
                findings.append('text_outside_canvas: ' + label)
            if locator in frames:
                frame = box(frames[locator])
                if frame is None or not within(frame, canvas):
                    findings.append('invalid_text_frame: ' + label)
                elif not within(geometry, frame):
                    findings.append('text_outside_intended_frame: ' + label)
    for locator in sorted(set(frames) - seen):
        findings.append('expected_text_element_missing: ' + locator)
    return findings
