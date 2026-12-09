# AI Customer Support Chatbot – AutoGen Multi-Agent System

## Project Overview
An AI-powered customer support chatbot built using Microsoft AutoGen and Streamlit. A Manager Agent automatically identifies customer queries and assigns them to the appropriate specialist agent.

## Technologies Used
- Python
- Microsoft AutoGen
- OpenAI API
- Streamlit
- Python Dotenv

## Multi-Agent Architecture

The system contains one Manager Agent and four specialist agents.

1. **Manager Agent:** Classifies customer queries and routes them to the appropriate specialist.
2. **Billing Agent:** Handles payments, invoices, refunds and subscription issues.
3. **Technical Support Agent:** Handles login problems, errors and technical issues.
4. **Order Support Agent:** Handles orders, delivery, tracking, cancellations and returns.
5. **General Support Agent:** Handles FAQs, account questions and general enquiries.

## Features
- Automatic query classification.
- Intelligent agent assignment.
- Specialist responses.
- Interactive Streamlit chatbot.
- Conversation history.

## Project Structure
```text
Customer_Support_MultiAgent/
│
├── app.py
├── manager_agent.py
├── support_agents.py
├── requirements.txt
├── README.md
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
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file and add your API key:
```text
OPENAI_API_KEY=your_api_key_here
```

4. Run the application:
```bash
streamlit run app.py
```

## Screenshots
Screenshots demonstrating the chatbot and specialist agent responses are included in the screenshots folder.

## Author
Developed as part of the Social Eagle GenAI Architect Buildathon.
