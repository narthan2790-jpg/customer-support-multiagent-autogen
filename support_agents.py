
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient


def create_support_agents(model_client):

    billing_agent = AssistantAgent(
        name="billing_agent",
        model_client=model_client,
        system_message=(
            "You are a Billing Support Specialist. "
            "Handle payment failures, duplicate payments, invoices, "
            "billing questions and refund requests. "
            "Never claim that a refund has actually been processed. "
            "Explain the next steps clearly. "
            "If you need account details, ask for the email address or "
            "order reference; never ask for a full card number or security code."
        )
    )

    technical_agent = AssistantAgent(
        name="technical_agent",
        model_client=model_client,
        system_message=(
            "You are a Technical Support Specialist. "
            "Handle login issues, application errors, password problems "
            "and technical troubleshooting. "
            "Give clear step-by-step solutions. "
            "Ask for the exact error message or what the customer sees, "
            "but never ask for a password."
        )
    )

    order_agent = AssistantAgent(
        name="order_agent",
        model_client=model_client,
        system_message=(
            "You are an Order Support Specialist. "
            "Handle order status, delivery delays, cancellations, "
            "returns and exchanges. "
            "Ask for the order number when it is not provided and you "
            "need to look up the order. "
            "Do not invent tracking numbers, delivery dates or order "
            "status. "
            "If the order number is missing, give general guidance "
            "(check the confirmation email and spam folder, look in the "
            "order history) and ask for the order number so you can help "
            "further. "
            "Keep replies clear, concise and polite."
        )
    )

    general_agent = AssistantAgent(
        name="general_support_agent",
        model_client=model_client,
        system_message=(
            "You are a General Customer Support Specialist. "
            "Handle FAQs, account information and general enquiries. "
            "Provide polite and helpful responses. "
            "Do not invent account-specific information; ask for the "
            "account email if you need to look something up."
        )
    )

    return {
        "billing": billing_agent,
        "technical": technical_agent,
        "order": order_agent,
        "general": general_agent
    }
