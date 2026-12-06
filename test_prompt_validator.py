"""
AI Creative Toolkit
Automated Validator Tests
License: MIT
"""

import unittest

from prompt_validator import (
    completeness_check,
    consistency_check,
    final_validation,
    validate_prompt,
)


VALID_PROMPT = """
Subject: A fashion model.
Scene: Modern city street.
Style: Cinematic photorealism.
Lighting: Soft natural daylight.
Composition: Medium close-up.
Aspect Ratio: 9:16.
No background music.
No transitions.
"""


class TestPromptValidator(unittest.TestCase):

    def test_complete_prompt(self):
        self.assertEqual(
            completeness_check(VALID_PROMPT), []
        )

    def test_missing_fields(self):
        self.assertTrue(
            completeness_check("A beautiful image.")
        )

    def test_chinese_prompt(self):
        prompt = (
            "主角：時尚模特。"
            "場景：城市街道。"
            "風格：電影寫實。"
            "燈光：自然光。"
            "構圖：半身特寫。"
            "比例：9:16。"
        )
        self.assertEqual(
            completeness_check(prompt), []
        )

    def test_consistent_prompt(self):
        self.assertEqual(
            consistency_check(VALID_PROMPT), []
        )

    def test_conflicting_ratios(self):
        self.assertTrue(
            consistency_check(
                "Aspect ratio: 9:16 and 16:9."
            )
        )

    def test_music_conflict(self):
        self.assertTrue(
            consistency_check(
                "No background music. "
                "Add background music."
            )
        )

    def test_transition_conflict(self):
        self.assertTrue(
            consistency_check(
                "No transitions. Add transitions."
            )
        )

    def test_final_validation(self):
        self.assertEqual(
            final_validation(VALID_PROMPT), []
        )

    def test_short_prompt(self):
        self.assertTrue(
            final_validation("Short prompt.")
        )

    def test_missing_ratio(self):
        self.assertIn(
            "No explicit aspect ratio detected.",
            final_validation("A cinematic image.")
        )

    def test_unfinished_placeholder(self):
        self.assertIn(
            "Unfinished placeholder detected.",
            final_validation(
                VALID_PROMPT + "\nTODO"
            )
        )

    def test_valid_prompt_result(self):
        self.assertTrue(
            validate_prompt(VALID_PROMPT)
        )

    def test_invalid_prompt_result(self):
        self.assertFalse(
            validate_prompt("Incomplete.")
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
