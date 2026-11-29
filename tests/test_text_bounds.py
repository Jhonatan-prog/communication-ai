"""Generic text geometry regressions; no case-specific artwork or fonts."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from verify_canva import verify


class TestTextBounds(unittest.TestCase):
    def run_check(self, **changes):
        e = {'type': 'text', 'locator_id': 'page-heading', 'left': 40,
             'top': 30, 'width': 300, 'height': 60,
             'textRegions': [{'characters': 'Sample heading'}]}
        e.update(changes)
        design = {'design_content': {'pages': [{'isEditable': True,
                    'dimensions': {'width': 400, 'height': 600},
                    'elements': [e]}]}}
        expected = {'text_frames': {'page-heading': {'left': 20, 'top': 20,
                     'width': 360, 'height': 100}}}
        return verify(design, expected)

    def test_fits(self):
        self.assertEqual(self.run_check()['status'], 'TECHNICAL_PASSED')

    def test_negative_left(self):
        self.assertIn('text_outside_canvas: page-heading',
                      self.run_check(left=-10)['findings'])

    def test_overflows_right(self):
        self.assertIn('text_outside_canvas: page-heading',
                      self.run_check(width=410)['findings'])

    def test_wrap_overflows_frame(self):
        self.assertIn('text_outside_intended_frame: page-heading',
                      self.run_check(height=120)['findings'])

    def test_missing_geometry_fails(self):
        self.assertIn('text_geometry_unverified: page-heading',
                      self.run_check(width=None)['findings'])

    def test_rotated_needs_review(self):
        self.assertIn('rotated_text_geometry_requires_review: page-heading',
                      self.run_check(rotation=15)['findings'])

    def test_expected_frame_missing_element(self):
        self.assertIn('expected_text_element_missing: page-heading',
                      self.run_check(locator_id='other-heading')['findings'])


if __name__ == '__main__':
    unittest.main()
