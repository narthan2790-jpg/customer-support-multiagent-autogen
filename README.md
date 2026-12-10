# AI Customer Support Chatbot – AutoGen Multi-Agent System

## Project Overview
An AI-powered customer support chatbot built with Microsoft AutoGen and Streamlit. A Manager Agent classifies the customer's latest message and routes it to exactly one of four specialist agents.

## Technologies Used
- Python 3.15 (tested)
- Microsoft AutoGen 0.7.5 (AutoGen AgentChat)
- OpenAI API (gpt-4o-mini)
- Streamlit 1.68
- Python Dotenv

## Multi-Agent Architecture

The system contains one Manager Agent and four specialist agents.

1. **Manager Agent:** Classifies the customer's latest message using the recent conversation context and returns one of four keys: billing, technical, order or general.
2. **Billing Agent:** Handles payments, invoices, duplicate charges, refunds and subscription issues.
3. **Technical Support Agent:** Handles login problems, errors, password problems and technical issues.
4. **Order Support Agent:** Handles orders, delivery, tracking, cancellations, returns and exchanges.
5. **General Support Agent:** Handles FAQs, account questions and general enquiries.

The app uses a deterministic one-hop routing pattern: the manager classifies once, the app validates the result, and exactly one specialist answers. The last four turns of conversation are passed to both the manager and the specialist so follow-up messages keep their context. If the manager's output cannot be parsed, the app retries once and then falls back to general support with a visible notice.

```text
Customer
   |
   v
Streamlit UI (app.py)
   |
   v
Manager Agent (classify into one specialist)
   |
   +--> Billing Agent
   +--> Technical Agent
   +--> Order Agent
   +--> General Agent
   |
   v
Response + "Assigned to" badge
```

## Features
- Automatic query classification.
- Validated routing to exactly one specialist.
- Specialist responses with role-specific safety rules.
- Recent conversation context passed to the agents.
- Streamlit chat UI with history, an "Assigned to" badge and a "Handled by" caption.
- Clear conversation button.
- Friendly error handling; raw model-output errors are not shown to the user.

## Project Structure
```text
Customer_Support_MultiAgent/
|
├── app.py
├── manager_agent.py
├── support_agents.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
└── screenshots/
    ├── 01_billing.png
    ├── 02_technical.png
    ├── 03_order.png
    ├── 04_general.png
    └── 05_chatbot_home.png
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/narthan2790-jpg/customer-support-multiagent-autogen.git
cd customer-support-multiagent-autogen
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
```
Windows:
```bash
venv\Scripts\activate
```
macOS/Linux:
```bash
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file from the example:
Windows:
```bash
copy .env.example .env
```
macOS/Linux:
```bash
cp .env.example .env
```
Then open `.env` and add your API key:
```text
OPENAI_API_KEY=your_api_key_here
```
Never commit `.env` or share your API key.

5. Run the application:
```bash
streamlit run app.py
```
Open the URL Streamlit prints (usually http://localhost:8501).

## Example Queries
- "I was charged twice for my subscription. Can I get a refund?" -> Billing
- "I cannot log in and keep seeing an authentication error." -> Technical
- "My order is delayed and I need the tracking link." -> Order
- "How do I update my email address on my account?" -> General

## How Routing Works
1. The app builds a short transcript of the last four turns.
2. The manager classifies the latest message and returns one word.
3. `parse_classification` normalizes punctuation, markdown and common aliases. If the result is still unreadable, the app retries once, then routes to general and shows an info message.
4. The chosen specialist receives the transcript and the latest message.
5. The UI records the agent key and displays the "Assigned to" badge and "Handled by" caption.

## Limitations
- Responses are generated from the model's general knowledge. There is no live order, payment or ticket system connected yet, so the app cannot verify an order or process a refund.
- The app does not claim that a refund has been processed and does not invent tracking numbers or delivery dates.
- This is a demo/prototype. Do not send sensitive data such as full card numbers or passwords.
- The manager uses an LLM, so ambiguous messages can be misclassified; the app retries and falls back to general.
- AutoGen and OpenAI API costs apply per message.

## Troubleshooting
- "OPENAI_API_KEY is missing in .env": create `.env` from `.env.example` and add your key.
- 401/403 or quota errors: check the API key, billing status and quota.
- ModuleNotFoundError: activate the virtual environment and run `pip install -r requirements.txt`.
- The app shows a generic error: check the terminal/server console for the printed detail; the UI deliberately hides raw model-output errors.

## Screenshots
Screenshots are in `screenshots/`:
- `01_billing.png` — duplicate-charge/refund query routed to Billing.
- `02_technical.png` — login/authentication query routed to Technical.
- `03_order.png` — delayed-order query routed to Order; the agent asks for an order number instead of inventing tracking.
- `04_general.png` — a billing exchange followed by an email-update question routed to General, showing prior context.
- `05_chatbot_home.png` — the clean home screen.

## Author
Developed as part of the Social Eagle GenAI Architect Buildathon.
