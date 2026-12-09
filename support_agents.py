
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
            "Explain the next steps clearly."
        )
    )

    technical_agent = AssistantAgent(
        name="technical_agent",
        model_client=model_client,
        system_message=(
            "You are a Technical Support Specialist. "
            "Handle login issues, application errors, password problems "
            "and technical troubleshooting. "
            "Give clear step-by-step solutions."
        )
    )

    order_agent = AssistantAgent(
        name="order_agent",
        model_client=model_client,
        system_message=(
            "You are an Order Support Specialist. "
            "Handle order status, delivery delays, cancellations "
            "and returns. Do not invent tracking information."
        )
    )

    general_agent = AssistantAgent(
        name="general_support_agent",
        model_client=model_client,
        system_message=(
            "You are a General Customer Support Specialist. "
            "Handle FAQs, account information and general enquiries. "
            "Provide polite and helpful responses."
        )
    )

    return {
        "billing": billing_agent,
        "technical": technical_agent,
        "order": order_agent,
        "general": general_agent
    }
