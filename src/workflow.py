"""Explainable, rule-based customer-support triage.

This module intentionally uses simple rules so that the demo is inspectable.
It is not a substitute for human review or a validated production model.
"""

from __future__ import annotations

INTENT_RULES = {
    "billing": ("refund", "charged", "payment", "invoice", "bill", "subscription"),
    "technical": ("error", "crash", "bug", "not working", "login", "unable to access"),
    "delivery": ("delivery", "shipment", "tracking", "parcel", "package", "not arrived"),
    "cancellation": ("cancel", "cancellation", "close my account", "stop renewal"),
}

HIGH_PRIORITY_TERMS = (
    "urgent", "immediately", "locked out", "fraud", "unauthorized",
    "safety", "cannot access my account",
)
MEDIUM_PRIORITY_TERMS = (
    "still waiting", "not working", "late", "incorrect", "charged twice",
)


def triage_message(message: str) -> dict[str, str]:
    """Return transparent intent, priority, routing, and review suggestions."""
    text = " ".join((message or "").lower().split())

    matched_intent = "general"
    matched_reason = "No specific intent keyword matched; use the general queue."

    for intent, keywords in INTENT_RULES.items():
        matches = [word for word in keywords if word in text]
        if matches:
            matched_intent = intent
            matched_reason = f"Intent matched keyword(s): {', '.join(matches)}."
            break

    if any(term in text for term in HIGH_PRIORITY_TERMS):
        priority = "high"
        priority_reason = "A high-priority indicator was found."
    elif any(term in text for term in MEDIUM_PRIORITY_TERMS):
        priority = "medium"
        priority_reason = "A medium-priority indicator was found."
    else:
        priority = "low"
        priority_reason = "No configured urgency indicator was found."

    teams = {
        "billing": "Billing Support",
        "technical": "Technical Support",
        "delivery": "Delivery Support",
        "cancellation": "Account Support",
        "general": "General Support",
    }

    # High priority and general/unknown intent are always sent for human review.
    review_required = priority == "high" or matched_intent == "general"
    reason = f"{matched_reason} {priority_reason}"

    return {
        "intent": matched_intent,
        "priority": priority,
        "assigned_team": teams[matched_intent],
        "review_required": "yes" if review_required else "no",
        "reason": reason,
    }
