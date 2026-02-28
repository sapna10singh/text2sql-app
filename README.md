# 🧠 Universal TEXT → SQL AI App

Turn plain English or Hindi questions into SQL queries instantly — no SQL knowledge needed!

Upload your Excel files, ask a question like *"show me all customers who bought electronics"* 
or *"जिन customers ने electronics खरीदा है उन्हें दिखाओ"*, and the AI automatically generates 
the SQL and shows you the results in a clean table.

Built with **Streamlit**, **Google Gemini AI**, and **SQLite**.

---

## Setup Instructions

1. Clone this repo
```
   git clone https://github.com/YOUR_USERNAME/text-to-sql-ai.git
   cd text-to-sql-ai
```

2. Install dependencies
```
   pip install -r requirements.txt
```

3. Create a `.env` file in the root folder and add your Gemini API key:
```
   GOOGLE_API_KEY=your_actual_key_here
```
   Get your key from: https://aistudio.google.com/app/apikey

4. Run the app
```
   streamlit run app.py
```

---

## How to Use
- Upload one or more Excel files using the sidebar
- Ask a question in English or Hindi
- The AI generates the SQL and shows you the results

---

## Tech Stack
- Python
- Streamlit
- Google Gemini AI
- SQLite
- Pandas
