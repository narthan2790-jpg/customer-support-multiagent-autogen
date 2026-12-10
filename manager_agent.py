
import re

from autogen_agentchat.agents import AssistantAgent


AGENT_KEYS = ("billing", "technical", "order", "general")

AGENT_ALIASES = {
    "billing_agent": "billing",
    "billing_support": "billing",
    "technical_agent": "technical",
    "technical_support": "technical",
    "order_agent": "order",
    "order_support": "order",
    "general_agent": "general",
    "general_support": "general",
    "general_support_agent": "general",
}


def parse_classification(text):
    """Extract the single agent key from the manager's response.

    Returns None when no recognised category is present. Keeping this
    deterministic lets app.py retry or fall back instead of showing a raw
    model-output error to the user.
    """

    if not text:
        return None

    cleaned = str(text).lower().replace("**", "").replace("`", "")
    tokens = re.findall(r"[a-z][a-z_]*", cleaned)

    for token in tokens:
        if token in AGENT_ALIASES:
            return AGENT_ALIASES[token]
        if token in AGENT_KEYS:
            return token

    return None


def create_manager_agent(model_client):

    manager = AssistantAgent(
        name="manager_agent",
        model_client=model_client,
        system_message="""
You are the Customer Support Manager Agent.

Your job is to classify the customer's latest message
and assign it to exactly ONE specialist.

Available specialists:

1. billing:
   Payments, invoices, duplicate charges and refunds.

2. technical:
   Login problems, errors and technical issues.

3. order:
   Orders, delivery, tracking, cancellation and returns.

4. general:
   FAQs, account questions and general enquiries.

Use the conversation context to understand follow-up messages.
For example, "what about the second charge?" refers to a
previous billing issue and should still be classified as billing.

Return ONLY one of these exact words, with no punctuation,
no explanation and no quotation marks:

billing
technical
order
general

Examples:

Customer: I was charged twice for my subscription. Can I get a refund?
Classification: billing

Customer: I cannot log in and keep seeing an authentication error.
Classification: technical

Customer: My order is delayed and I need the tracking link.
Classification: order

Customer: How do I update the email address on my account?
Classification: general
"""
    )

    return manager
