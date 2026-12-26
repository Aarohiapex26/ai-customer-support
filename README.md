# 🤖 AI Customer Support Agent

An AI-powered support agent that reads customer emails, understands what each person needs, and either **replies on its own** or **hands the conversation to a human**. Every email, ticket, and decision is saved so nothing gets lost.

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![PydanticAI](https://img.shields.io/badge/PydanticAI-agent-E92063)
![Supabase](https://img.shields.io/badge/Supabase-PostgreSQL-3ECF8E?logo=supabase&logoColor=white)
![Gmail API](https://img.shields.io/badge/Gmail-API-EA4335?logo=gmail&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-ready-2496ED?logo=docker&logoColor=white)

---

## 💡 What is this project?

Small businesses spend a lot of time answering the same questions: shipping times, return rules, product details. This project automates that first line of support.

It watches a Gmail inbox, reads each new message, and decides what to do:

- ✅ **Simple, answerable question?** The agent writes a helpful reply using the company's own knowledge base.
- 🙋 **Complaint, unclear request, or sensitive topic?** The agent escalates it to a human instead of guessing.

Everything is tracked as a **ticket** with its full message history, so a person can always see what happened and why.

---

## 📸 Demo


### 1. A customer sends an email
<img width="1492" height="137" alt="image (3)" src="https://github.com/user-attachments/assets/c9510645-811f-46eb-94cd-d252e300d5a7" />


### 2. The AI agent replies in the same thread
<img width="1515" height="447" alt="image (2)" src="https://github.com/user-attachments/assets/330bd4e2-d60e-45bc-aa26-a1a909328013" />


### 3. Everything is saved in Supabase
<img width="1600" height="761" alt="image (4)" src="https://github.com/user-attachments/assets/7225856c-4f35-4ba0-a374-9c8fc884969a" />


### 4. Tables in Supabase
<img width="895" height="780" alt="image (5)" src="https://github.com/user-attachments/assets/31f0cda3-8767-4d4d-818d-d9394a063777" />


### 5. Admin Dashboard
<img width="801" height="630" alt="image (7)" src="https://github.com/user-attachments/assets/6c8899ea-c01e-460b-9518-512129bf4c36" />


<img width="1537" height="897" alt="image (8)" src="https://github.com/user-attachments/assets/493da68f-904e-4c2f-a99e-3242f7d24080" />

---

## ✨ Features

- 📬 **Gmail integration:** reads new messages and replies inside the same email thread
- 🧠 **Smart triage:** classifies each message and chooses between replying and escalating
- 📚 **Knowledge-base answers:** replies are grounded in company information, not invented
- 🎫 **Ticketing:** each conversation becomes a ticket with every message attached
- 🖥️ **Admin dashboard:**  a central web UI to view tickets, manage escalations, send human                                     replies, and edit the knowledge base
- 🧾 **Event log:** every processed email is recorded with its outcome, attempts, and errors
- 🛡️ **Built-in safeguards:** the agent never answers its own outgoing messages, and an email that keeps failing is retired after 3 attempts instead of looping forever
- 🧪 **Evaluations:** a golden dataset of example emails to measure and improve quality
- 🐳 **Docker-ready:** packaged so it can run on any machine or server

---

## 🔄 How it works

```mermaid
flowchart LR
    A[📩 Gmail inbox] --> B[⚙️ Poller]
    B --> C[🔄 Pipeline]
    C --> D{🧠 AI decision}
    D -->|Reply| E[📤 Send reply]
    D -->|Escalate| F[👤 Human review]
    C --> G[(🗄️ Supabase)]
    E --> G
    F --> G
```


| Step | What happens |
| :---: | --- |
| 1️⃣ | The **poller** regularly checks Gmail for new messages |
| 2️⃣ | The **pipeline** saves the message and creates or updates a ticket |
| 3️⃣ | The **AI agent** classifies the message and looks up the knowledge base |
| 4️⃣ | A reply is sent, or the ticket is escalated to a human |
| 5️⃣ | The email is labeled **AI-processed** so it is never handled twice |

---

## 🧠 Design highlights

- **Structured AI output:** PydanticAI forces the model to return strictly typed data (category, action, reply text), so the app can trust what it receives.
- **Two-model setup:** a small, fast model classifies messages and a stronger one writes replies, which keeps cost and latency low.
- **Provider-agnostic:** the models are plain settings, so the project works with Gemini, Claude, or other supported providers without code changes.
- **Reliable by default:** each email has an event record with retry tracking, so failures are visible and never silently lost.
- **Human in the loop:** when the agent is unsure, a person takes over.

---

## 🧰 Tech stack

| Area | Tool |
| --- | --- |
| 🐍 Language | Python 3.13 |
| 📦 Package manager | uv |
| 🤖 AI framework | PydanticAI |
| 🧠 Language models | Gemini, Claude, or any supported model |
| 📧 Email | Gmail API with OAuth |
| 🗄️ Database | Supabase (PostgreSQL) |
| 🖥️ Frontend  |  React Admin Dashboard  |
| 🐳 Packaging | Docker |

---

## 🗃️ Data model

| Table | Purpose |
| --- | --- |
| 🎫 `tickets` | One row per customer conversation (linked to a Gmail thread) |
| 💬 `messages` | Every incoming and outgoing email, with direction and sender |
| 🧾 `events` | Processing log per email: status, attempts, and results |
| 📚 `knowledge_base` | Company information the agent uses to answer questions |

---

## 📁 Project structure

```text
ai-customer-support/
├── app/                   # 🧩 core application
│   ├── config.py          #    settings
│   ├── gmail.py           #    Gmail client (read, label, reply)
│   ├── pipeline.py        #    message handling logic
│   ├── poller.py          #    polling loop
│   └── main.py
├── dashboard/             # 📊 admin & analytics dashboard
├── evals/                 # ✅ evaluation dataset and scripts
├── knowledge_base/        # 📚 markdown files used as company knowledge
├── scripts/               # 🛠️ helper scripts
├── supabase/              # 🗄️ database migrations
├── dockerfile
├── docker-compose.yml
└── pyproject.toml
```

---

## 🗺️ Roadmap

- [x] Gmail polling and threaded replies
- [x] Tickets, messages, and event tracking in Supabase
- [x] Knowledge base
- [x] Evaluation dataset
- [x] Docker configuration
- [x] React admin dashboard for managing tickets


---

## 🔐 Notes

- Built for demos and learning, and meant to run against a **dedicated test Gmail account**.
- Secrets live in a local `.env` file that is never committed.

---





---

⭐ If you like this project, give it a star!
