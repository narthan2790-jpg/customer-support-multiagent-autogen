
import asyncio
import os
import streamlit as st

from dotenv import load_dotenv
from autogen_ext.models.openai import OpenAIChatCompletionClient

from manager_agent import create_manager_agent, parse_classification
from support_agents import create_support_agents

load_dotenv()

st.set_page_config(
    page_title="AI Customer Support",
    page_icon="🤖",
    layout="centered"
)


MAX_HISTORY_TURNS = 4
MODEL_NAME = "gpt-4o-mini"
REQUEST_TIMEOUT_SECONDS = 30


def build_history_text(messages, max_turns=MAX_HISTORY_TURNS):
    """Return a compact transcript of recent turns for the LLM context."""

    recent_messages = messages[-(max_turns * 2):]
    lines = []

    for message in recent_messages:
        role = "Customer" if message.get("role") == "user" else "Support"
        content = str(message.get("content", "")).strip()
        if content:
            lines.append(f"{role}: {content}")

    return "\n".join(lines)


async def handle_customer_query(customer_query, history=""):

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError("OPENAI_API_KEY is missing in .env")

    model_client = OpenAIChatCompletionClient(
        model=MODEL_NAME,
        api_key=api_key,
        timeout=REQUEST_TIMEOUT_SECONDS
    )

    try:
        manager = create_manager_agent(model_client)
        specialists = create_support_agents(model_client)

        context = ""
        if history and history.strip():
            context = f"Conversation so far:\n{history}\n\n"

        # Step 1: Manager classifies the latest message, with context.
        manager_result = await manager.run(
            task=(
                f"{context}Customer's latest message: {customer_query}\n"
                "Classify the latest message using the categories above."
            )
        )

        assigned_agent = parse_classification(
            str(manager_result.messages[-1].content)
        )

        used_fallback = False

        # Step 2: Retry once if the manager output is not parseable.
        if assigned_agent is None:
            retry_manager = create_manager_agent(model_client)
            retry_result = await retry_manager.run(
                task=(
                    f"{context}Customer's latest message: {customer_query}\n"
                    "Reply with ONLY one of these exact words, no "
                    "punctuation: billing, technical, order, general."
                )
            )
            assigned_agent = parse_classification(
                str(retry_result.messages[-1].content)
            )

        # Step 3: Fall back to general only after the retry fails.
        if assigned_agent is None:
            assigned_agent = "general"
            used_fallback = True

        # Step 4: Assigned specialist handles the query with context.
        specialist = specialists[assigned_agent]
        specialist_result = await specialist.run(
            task=f"{context}Customer's latest message: {customer_query}"
        )

        response = str(specialist_result.messages[-1].content)

        return assigned_agent, response, used_fallback

    finally:
        await model_client.close()


# Application interface
st.title("🤖 AI Customer Support Chatbot")

st.write(
    "Welcome! Our AI Manager will assign your query "
    "to the appropriate customer support specialist."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

_, clear_column = st.columns([6, 1])
if clear_column.button("Clear", help="Start a new conversation"):
    st.session_state.messages = []
    st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message.get("agent"):
            st.caption(f"Handled by: {message['agent']}")

customer_query = st.chat_input(
    "How can we help you today?"
)

if customer_query:
    st.session_state.messages.append({
        "role": "user",
        "content": customer_query
    })

    with st.chat_message("user"):
        st.markdown(customer_query)

    with st.chat_message("assistant"):
        with st.spinner("Manager is assigning your query..."):
            try:
                history = build_history_text(st.session_state.messages[:-1])
                agent_name, answer, used_fallback = asyncio.run(
                    handle_customer_query(customer_query, history)
                )

                if used_fallback:
                    st.info(
                        "I could not classify the message confidently, "
                        "so I routed it to general support."
                    )

                st.success(
                    f"Assigned to: {agent_name.replace('_', ' ').title()}"
                )

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "agent": agent_name
                })

            except Exception as error:
                print(f"Customer support request failed: {error}")
                st.error(
                    "Something went wrong. Please check your API key "
                    "and connection, then try again."
                )
                st.markdown(
                    "I'm sorry, I couldn't process that request. "
                    "Please try again."
                )
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": (
                        "I'm sorry, I couldn't process that request. "
                        "Please try again."
                    ),
                    "agent": "error"
                })
