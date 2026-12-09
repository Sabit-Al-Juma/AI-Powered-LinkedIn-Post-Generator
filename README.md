# AI-Powered LinkedIn Post Generator

Generate a ready-to-edit LinkedIn post from a topic and a language. Built with **LangChain** and **Google Gemini 2.5 Flash**.

The app first classifies your topic as **Tech** or **General**, then routes it to a writer agent specialized for that category.

## Features

- **Automatic topic classification** into Tech or General
- **Conditional routing** to the matching writer agent using `RunnableBranch`
- **Multilingual output** in the language you choose
- **Consistent format:** 2–4 short paragraphs ending with a question or call-to-action
- **Two ways to run:** Python script or Google Colab notebook with an interactive form

## How It Works

```mermaid
flowchart LR
    A[Topic + Language] --> B[Classifier Agent]
    B -->|Tech| C[Tech Writer Agent]
    B -->|General| D[General Writer Agent]
    C --> E[LinkedIn Post]
    D --> E
```

| Agent | Role |
|---|---|
| Classifier | Labels the topic as `Tech` or `General` |
| Tech Writer | Writes informative posts on technology topics |
| General Writer | Writes engaging posts on all other topics |

## Tech Stack

- Python
- LangChain (`langchain`, `langchain-openai`)
- Google Gemini 2.5 Flash, accessed through its OpenAI-compatible endpoint
- `python-dotenv` for environment variables

## Project Structure

```
.
├── main.py              # Entry point
├── workflow.py          # Classification and routing logic
├── agents.py            # Classifier and writer chains
├── prompts.py           # Prompt templates
├── config.py            # Model configuration
├── requirements.txt     # Dependencies
├── .env.example         # Environment variable template
└── AI_Powered_LinkedIn_Post_Generator.ipynb   # Colab notebook
```

## Getting Started

### Prerequisites

- Python 3.10 or later
- A Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey)

### Installation

1. Clone the repository

   ```bash
   git clone https://github.com/Sabit-Al-Juma/AI-Powered-LinkedIn-Post-Generator.git
   cd AI-Powered-LinkedIn-Post-Generator
   ```

2. Create and activate a virtual environment

   ```bash
   python -m venv venv
   source venv/bin/activate      # macOS / Linux
   venv\Scripts\activate         # Windows
   ```

3. Install dependencies

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file from the template

   ```bash
   cp .env.example .env          # macOS / Linux
   copy .env.example .env        # Windows
   ```

   Then add your key:

   ```
   GEMINI_API_KEY=your_api_key_here
   ```

### Run

```bash
python main.py
```

This generates an English post about *AI in Healthcare*. To change it, edit the `topic` and `language` values at the bottom of `main.py`.

### Use in Your Own Code

```python
from main import generate_linkedin_post

result = generate_linkedin_post(
    topic="Remote Work Productivity",
    language="Bengali"
)

# result contains: topic, language, category, post
```

## Run in Google Colab

1. Open `AI_Powered_LinkedIn_Post_Generator.ipynb` in Google Colab.
2. In **Secrets**, add your Gemini API key under the name `Gemini` and enable notebook access.
3. Run the `pip install` cell first, then run the remaining cells in order.
4. Enter a topic, pick a language (English, Bengali, Spanish, French or Arabic) and click **Generate Post**.

## Notes

- Review each post for accuracy before publishing.
- Never commit your `.env` file. It is already listed in `.gitignore`.

## Author

[Sabit-Al-Juma](https://github.com/Sabit-Al-Juma)
