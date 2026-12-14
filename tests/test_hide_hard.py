"""Unit tests for the Hide Hard Button Anki add-on."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from hide_hard_button import (  # noqa: E402
    filter_answer_buttons,
    handle_answer_card,
    resolve_key_2_behavior,
)


def _make_reviewer(button_count: int) -> SimpleNamespace:
    return SimpleNamespace(
        mw=SimpleNamespace(
            col=SimpleNamespace(
                sched=SimpleNamespace(answerButtons=lambda _card: button_count)
            )
        )
    )


class HideHardButtonTests(unittest.TestCase):
    def test_filter_removes_hard_on_4_button_card(self) -> None:
        buttons = ((1, "Again"), (2, "Hard"), (3, "Good"), (4, "Easy"))
        result = filter_answer_buttons(buttons, None, None)
        self.assertEqual(result, ((1, "Again"), (3, "Good"), (4, "Easy")))

    def test_filter_removes_hard_on_3_button_card(self) -> None:
        buttons = ((1, "Again"), (2, "Hard"), (3, "Good"))
        result = filter_answer_buttons(buttons, None, None)
        self.assertEqual(result, ((1, "Again"), (3, "Good")))

    def test_filter_preserves_good_on_2_button_card(self) -> None:
        buttons = ((1, "Again"), (2, "Good"))
        result = filter_answer_buttons(buttons, None, None)
        self.assertEqual(result, buttons)

    def test_resolve_key_2_behavior_defaults_and_validation(self) -> None:
        self.assertEqual(resolve_key_2_behavior(None), "disable")
        self.assertEqual(resolve_key_2_behavior({}), "disable")
        self.assertEqual(
            resolve_key_2_behavior({"key_2_behavior": "invalid"}), "disable"
        )
        self.assertEqual(resolve_key_2_behavior({"key_2_behavior": 123}), "disable")
        self.assertEqual(
            resolve_key_2_behavior({"key_2_behavior": "remap_to_good"}),
            "remap_to_good",
        )
        self.assertEqual(resolve_key_2_behavior({"key_2_behavior": "allow"}), "allow")

    def test_handle_answer_card_disable(self) -> None:
        reviewer = _make_reviewer(4)
        result = handle_answer_card(
            (True, 2), reviewer, object(), lambda: {"key_2_behavior": "disable"}
        )
        self.assertEqual(result, (False, 2))

    def test_handle_answer_card_remap_to_good(self) -> None:
        reviewer = _make_reviewer(4)
        result = handle_answer_card(
            (True, 2), reviewer, object(), lambda: {"key_2_behavior": "remap_to_good"}
        )
        self.assertEqual(result, (True, 3))

    def test_handle_answer_card_allow(self) -> None:
        reviewer = _make_reviewer(4)
        result = handle_answer_card(
            (True, 2), reviewer, object(), lambda: {"key_2_behavior": "allow"}
        )
        self.assertEqual(result, (True, 2))

    def test_handle_answer_card_ignores_2_button_card(self) -> None:
        reviewer = _make_reviewer(2)
        result = handle_answer_card(
            (True, 2), reviewer, object(), lambda: {"key_2_behavior": "disable"}
        )
        self.assertEqual(result, (True, 2))

    def test_handle_answer_card_passes_through_other_eases_and_vetoed(self) -> None:
        reviewer = _make_reviewer(4)
        for ease in (1, 3, 4):
            self.assertEqual(
                handle_answer_card(
                    (True, ease),
                    reviewer,
                    object(),
                    lambda: {"key_2_behavior": "disable"},
                ),
                (True, ease),
            )
        self.assertEqual(
            handle_answer_card(
                (False, 2),
                reviewer,
                object(),
                lambda: {"key_2_behavior": "remap_to_good"},
            ),
            (False, 2),
        )


if __name__ == "__main__":
    unittest.main()
