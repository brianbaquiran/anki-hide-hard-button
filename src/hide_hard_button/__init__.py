"""Hide Hard Button Anki add-on.

Removes the Hard (ease 2) answer button on 3- and 4-button cards while keeping
Again, Good, and Easy. Makes the `2` keyboard shortcut behavior configurable.
"""

from __future__ import annotations

from typing import Any, Callable

HARD_EASE = 2
GOOD_EASE = 3
DEFAULT_KEY_2_BEHAVIOR = "disable"
VALID_KEY_2_BEHAVIORS = frozenset({"disable", "remap_to_good", "allow"})


def resolve_key_2_behavior(config: dict[str, Any] | None) -> str:
    """Return a validated key_2_behavior setting from add-on config."""
    if not isinstance(config, dict):
        return DEFAULT_KEY_2_BEHAVIOR
    behavior = config.get("key_2_behavior", DEFAULT_KEY_2_BEHAVIOR)
    if isinstance(behavior, str) and behavior in VALID_KEY_2_BEHAVIORS:
        return behavior
    return DEFAULT_KEY_2_BEHAVIOR


def filter_answer_buttons(
    buttons_tuple: tuple[tuple[int, str], ...],
    reviewer: Any,
    card: Any,
) -> tuple[tuple[int, str], ...]:
    """Remove the Hard button (ease 2) when at least 3 answer buttons exist."""
    if len(buttons_tuple) < 3:
        return buttons_tuple
    return tuple(
        (ease, label) for ease, label in buttons_tuple if ease != HARD_EASE
    )


def handle_answer_card(
    ease_tuple: tuple[bool, int],
    reviewer: Any,
    card: Any,
    get_config: Callable[[], dict[str, Any] | None],
) -> tuple[bool, int]:
    """Apply configured behavior when ease 2 is triggered on 3+ button cards."""
    proceed, ease = ease_tuple
    if not proceed or ease != HARD_EASE:
        return ease_tuple

    # On 2-button cards, ease 2 is Good; never block or remap it.
    if reviewer.mw.col.sched.answerButtons(card) < 3:
        return ease_tuple

    behavior = resolve_key_2_behavior(get_config())
    if behavior == "disable":
        return (False, ease)
    if behavior == "remap_to_good":
        return (True, GOOD_EASE)
    return ease_tuple


def _register_anki_hooks() -> None:
    """Register GUI hooks when running inside Anki Desktop."""
    from aqt import gui_hooks, mw

    def _on_will_answer_card(
        ease_tuple: tuple[bool, int], reviewer: Any, card: Any
    ) -> tuple[bool, int]:
        return handle_answer_card(
            ease_tuple,
            reviewer,
            card,
            lambda: mw.addonManager.getConfig(__name__),
        )

    gui_hooks.reviewer_will_init_answer_buttons.append(filter_answer_buttons)
    gui_hooks.reviewer_will_answer_card.append(_on_will_answer_card)


try:
    import aqt  # noqa: F401

    _register_anki_hooks()
except ImportError:
    # Allows importing module outside Anki for unit testing.
    pass
