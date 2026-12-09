
import asyncio
import os
import streamlit as st

from dotenv import load_dotenv
from autogen_ext.models.openai import OpenAIChatCompletionClient

from manager_agent import create_manager_agent
from support_agents import create_support_agents

load_dotenv()

st.set_page_config(
    page_title="AI Customer Support",
    page_icon="🤖",
    layout="centered"
)


async def handle_customer_query(customer_query):

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError("OPENAI_API_KEY is missing in .env")

    model_client = OpenAIChatCompletionClient(
        model="gpt-4o-mini",
        api_key=api_key
    )

    try:
        manager = create_manager_agent(model_client)
        specialists = create_support_agents(model_client)

        # Step 1: Manager classifies the customer query
        manager_result = await manager.run(
            task=f"Classify this customer query: {customer_query}"
        )

        assigned_agent = str(
            manager_result.messages[-1].content
        ).strip().lower()

        # Step 2: Validate manager's routing decision
        if assigned_agent not in specialists:
            raise ValueError(
                f"Manager returned an invalid agent: {assigned_agent}"
            )

        # Step 3: Assigned specialist handles the query
        specialist = specialists[assigned_agent]

        specialist_result = await specialist.run(
            task=customer_query
        )

        response = str(
            specialist_result.messages[-1].content
        )

        return assigned_agent, response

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

if "last_agent" not in st.session_state:
    st.session_state.last_agent = ""

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message.get("agent"):
            st.caption(
                f"Handled by: {message['agent']}"
            )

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
                agent_name, answer = asyncio.run(
                    handle_customer_query(customer_query)
                )

                st.success(
                    f"Assigned to: {agent_name.replace('_', ' ').title()}"
                )

                st.markdown(answer)

                st.session_state.last_agent = agent_name

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "agent": agent_name
                })

            except Exception as error:
                st.error(f"Error: {error}")
