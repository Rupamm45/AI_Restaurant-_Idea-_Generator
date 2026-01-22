

🍉 AI Restaurant Idea Generator
📖 Project Overview

The AI Restaurant Idea Generator is a simple and interactive *Streamlit web application* that generates a *fancy restaurant name* and *5 signature menu items* based on the cuisine selected by the user. 

Built using LangChain, Google Gemini, and Streamlit, this project demonstrates how Large Language Models (LLMs) can be integrated into real-world applications for creative idea generation.

Users simply choose a cuisine, and the AI instantly generates:

A fancy restaurant name

A list of curated menu items

🧠 Problem Statement

Coming up with unique restaurant names and menus can be time-consuming and creatively challenging.

This project solves that problem by:

Leveraging AI to generate creative ideas

Providing instant results through a simple web interface

Making AI-powered creativity accessible to everyone

🏗️ Project Structure
AI-Restaurant-Generator/
│
├── app.py
├── langchain_helper.py
├── .env
├── requirements.txt
└── README.md

⚙️ Application Workflow
1️⃣ User Interaction (Frontend)

User selects a cuisine from the sidebar

UI built using Streamlit

2️⃣ AI Processing (Backend)

Prompt templates are created using LangChain

Requests are sent to Google Gemini (gemini-2.5-flash)

AI generates:

Restaurant name

Menu items

3️⃣ Result Display

Restaurant name displayed prominently

Menu items shown as a list

Errors handled gracefully

🧩 Key Files Explained
app.py

Streamlit frontend

Handles UI elements:

Sidebar cuisine selection

Display of AI-generated results

Calls AI logic from langchain_helper.py

langchain_helper.py

Backend AI logic

Loads environment variables

Initializes Gemini LLM

Uses:

PromptTemplate

OutputParser

Generates restaurant names and menu items

🛠️ Tech Stack

Programming Language: Python

Frontend: Streamlit

AI Framework: LangChain

LLM: Google Gemini (gemini-2.5-flash)

Environment Management: python-dotenv

IDE & Tools: VS Code, Conda

Version Control: Git & GitHub

🔑 Environment Setup

Create a .env file and add your Google API key:

GOOGLE_API_KEY=your_api_key_here

▶️ How to Run the Project
Step 1: Clone the Repository
git clone https://github.com/Rupamm45
cd AI-Restaurant-Generator

Step 2: Install Dependencies
pip install -r requirements.txt

Step 3: Run the Application
streamlit run app.py

✨ Features

AI-powered restaurant name generation

Signature menu creation

Multiple cuisine support

Clean and interactive UI

Error handling for API issues

📌 Future Enhancements

Add more cuisines

Allow custom prompts

Save generated ideas

Deploy on Streamlit Cloud

Add theme-based restaurant ideas

👤 Author

Rupam Mukherjee
Software Engineer | Java | Python | Full-Stack Developer | AI & ML Enthusiast

📧 Email: rupamm963@gmail.com

⭐ Acknowledgement

Special thanks to:

LangChain community

Google Gemini API

Streamlit open-source contributors