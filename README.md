## 🚀 Running Locally

### Prerequisites
- Python 3.10+ installed
- [uv](https://docs.astral.sh/uv/) package manager installed
- n8n running locally (see n8n setup below)

### Setup Steps

1. **Clone the repository**
```bash
   git clone https://github.com/mahima0924/personal_assistant.git
   cd personal_assistant
```

2. **Install dependencies using uv**
```bash
   uv sync
```

3. **Set up n8n workflow**
   - Make sure n8n is running locally (`docker run` or `npm install n8n -g && n8n start`)
   - Import the workflow JSON into your n8n instance
   - Update the webhook URL in `app.py` to match your local n8n webhook URL

4. **Run the Streamlit app**
```bash
   streamlit run app.py
```

5. **Open in browser**
   - The app will automatically open at `http://localhost:8501`
   - If it doesn't open automatically, visit the URL shown in your terminal

### Notes
- Make sure your n8n workflow is **Active** before testing
- You'll need your own API keys/credentials for Groq, Google (Calendar, Gmail, Sheets), and SerpApi
