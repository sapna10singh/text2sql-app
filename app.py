from dotenv import load_dotenv
import streamlit as st
import os
import sqlite3
import pandas as pd
import google.generativeai as genai

# ENV + GEMINI CONFIG
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

DB_NAME = "database.db"

# DB UTILS
def get_connection():
    return sqlite3.connect(DB_NAME)

def get_db_schema():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT name FROM sqlite_master 
        WHERE type='table'
    """)
    tables = cur.fetchall()

    schema = ""
    for table in tables:
        table = table[0]
        cur.execute(f"PRAGMA table_info({table});")
        cols = cur.fetchall()
        col_names = [c[1] for c in cols]
        schema += f"Table {table} columns: {', '.join(col_names)}\n"

    conn.close()
    return schema

def run_sql(sql):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(sql)
    rows = cur.fetchall()
    cols = [desc[0] for desc in cur.description] if cur.description else []
    conn.close()
    return rows, cols

def upload_excel_to_db(files):
    conn = get_connection()
    cur = conn.cursor()

    # STEP 1: DROP ALL EXISTING TABLES
    cur.execute("""
        SELECT name FROM sqlite_master WHERE type='table'
    """)
    tables = cur.fetchall()

    for table in tables:
        cur.execute(f"DROP TABLE IF EXISTS'{table[0]}'")

    conn.commit()

    # STEP 2: LOAD NEW EXCEL FILES
    for file in files:
        table_name = os.path.splitext(file.name)[0].upper()
        df = pd.read_excel(file)
        df.to_sql(table_name, conn, if_exists="replace", index=False)

    conn.close()

# GEMINI SQL GENERATOR
def get_sql_from_gemini(question, schema):
    model = genai.GenerativeModel("models/gemini-2.5-flash")

    prompt = f"""
You are an expert SQL generator for SQLite.

Database schema:
{schema}

Rules:
- Generate ONLY valid SQLite SQL
- Use JOINs, CTEs, window functions if required
- No explanations
- No ```sql fences
- End query with semicolon

User Question:
{question}
"""

    response = model.generate_content(prompt)
    return response.text.strip()

# STREAMLIT UI
st.set_page_config("Universal SQL App", "🧠", layout="wide")
st.title("🧠 Universal TEXT → SQL AI App")
st.caption("Upload unlimited Excel files • Ask in any language • Advanced SQL supported")

# SIDEBAR: FILE UPLOAD
with st.sidebar:
    st.header("📁 Upload Excel Files")
    files = st.file_uploader(
        "Upload one or more Excel files",
        type=["xlsx"],
        accept_multiple_files=True
    )

    if st.button("📥 Load into Database") and files:
        upload_excel_to_db(files)
        st.success("Excel files loaded as SQL tables!")

    st.divider()
    st.subheader("📊 Current DB Schema")
    st.code(get_db_schema())

# MAIN QUERY AREA
question = st.text_input(
    "Ask your question (English / Hindi / any Indian language)",
    placeholder="जिन customers ने electronics खरीदा है उन्हें दिखाओ"
)

if st.button("🚀 Run Query") and question:
    with st.spinner("Generating SQL..."):
        schema = get_db_schema()
        sql = get_sql_from_gemini(question, schema)

        st.subheader("Generated SQL")
        st.code(sql, language="sql")

        try:
            rows, cols = run_sql(sql)
            if rows:
                df = pd.DataFrame(rows, columns=cols)
                st.subheader("Results")
                st.dataframe(df)
            else:
                st.warning("Query ran successfully but returned no results.")
        except Exception as e:
            st.error(f"SQL Error: {e}")

# conda activate D:\conda_envs\text2sql
# streamlit run app.py

# conda install openpyxl -y
