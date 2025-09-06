# n8n Article Writer Automation

This guide is for absolute beginners who want to automate article writing using n8n and Streamlit, with no prior technical experience required. It explains the workflow, the nodes used, and how the files `article.py` and `n8n-article-streamlit.json` fit together.

---

## What is This Automation?
This project lets you generate high-quality articles automatically. You enter a topic and preferences in a simple web app (Streamlit), and n8n orchestrates research, AI writing, and formatting for you.

---

## How Does It Work?
1. **You use the Streamlit app (`article.py`)** to enter your topic, article length, writing style, and audience.
2. **The app sends your request to n8n** via a webhook URL.
3. **n8n fetches research sources** (news, Wikipedia, etc.), processes them, and sends them to an AI model (like GPT-4o) to write the article.
4. **n8n formats the article** and sends it back to the Streamlit app, which displays it for you.

---

## Main Components

### 1. `article.py` (Streamlit App)
- Provides a user-friendly web interface.
- Lets you enter your topic and preferences.
- Sends your request to n8n and displays the generated article.

### 2. `n8n-article-streamlit.json` (n8n Workflow)
This file defines the automation workflow in n8n. The main nodes are:

- **Webhook Node**: Receives requests from the Streamlit app.
- **Research Sources Node**: Gathers news and Wikipedia data about your topic.
- **Process Research Node**: Cleans and organizes the research data.
- **Message a Model Node**: Sends the research and your preferences to an AI model to generate the article.
- **Format Article Node**: Formats the AI-generated article, calculates word count, reading time, etc.
- **Respond to Webhook Node**: Sends the final article back to the Streamlit app.

---

## Step-by-Step Setup (No Coding Required)

### 1. Install n8n
- Go to [n8n.io](https://n8n.io/) and follow the instructions to install n8n on your computer.

### 2. Import the Workflow
- Open n8n in your browser.
- Import `n8n-article-streamlit.json` (use the Import button in n8n).
- Make sure the workflow is active.

### 3. Set Up API Keys
- The workflow uses NewsAPI and OpenAI. You need API keys for these services.
- Add your API keys in n8n's credentials section (follow n8n's prompts).

### 4. Run the Streamlit App
- Make sure you have Python installed.
- Install Streamlit: `pip install streamlit requests`
- Run the app: `streamlit run article.py`
- Enter your n8n webhook URL (shown in the n8n Webhook node, e.g., `http://localhost:5678/webhook/article-generator`).

### 5. Generate Articles
- Enter your topic and preferences in the app.
- Click "Generate Article".
- Wait for your article to appear!

---

## What Each Node Does (in Simple Terms)
- **Webhook**: Listens for your request.
- **Research Sources**: Finds news and Wikipedia info about your topic.
- **Process Research**: Organizes the info for the AI.
- **Message a Model**: Asks AI to write the article.
- **Format Article**: Makes the article neat and readable.
- **Respond to Webhook**: Sends the article back to you.

---

## Troubleshooting
- If you get errors, check your API keys and webhook URL.
- Make sure n8n is running and the workflow is active.
- If the article takes too long, increase the timeout in the Streamlit sidebar.

---

## For Laymen
- You don't need to code or understand technical details.
- Just follow the steps above and use the app and workflow as described.
- All the "nodes" are like steps in a recipe—each does one job to help create your article.

---

## Files in View
- `article.py`: The Streamlit app for entering your topic and viewing articles.
- `n8n-article-streamlit.json`: The n8n workflow that automates research and writing.

---

**Enjoy automated article writing!**

If you need help, check the n8n documentation or ask in their community forums.
