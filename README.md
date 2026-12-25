# **Covid-19 Records — CST1510 CW2**

This Streamlit app lets users browse, chart, manage, and ask questions about country-level COVID-19 records, with account login and session tracking built in.

# What the App Does

Accounts & Sessions: Users can sign up and log in (session.py handles session state and uses st.query_params with username and role so refreshes don't log people out).

**Data View**: Search and sort country records on the Data page.

**Charts & Stats**: Explore visual summaries on the Dashboard page.

**Record CRUD**: Add, edit, and remove entries on the Manage page using SQLite (DATA/app.db).

**AI Chat**: Ask questions about the data through the Ask AI page.

# Dataset & Database

Country records come from the disease.sh API (https://disease.sh/v3/covid-19/countries), fetched by DataFetcher in fetch_data.py into DATA/raw.csv (231 rows across 8 columns covering location and COVID-19 figures), then loaded into SQLite (DATA/app.db). Keeping DATA/app.db in the repo avoids missing-table errors when deploying.

# Getting Started

**Clone the repository and open the project folder.**

**Set up a virtual environment and install dependencies:**

python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

**Optional — refresh raw data or rebuild the SQLite database:**

python fetch_data.py
python load_data.py

**Launch the app:**

streamlit run app.py

# AI Key Setup

The Ask AI feature reads an API key from .streamlit/secrets.toml (or from Streamlit Community Cloud's Secrets settings). Keep .streamlit/secrets.toml out of Git so your key stays private:

AI_API_KEY = "your-key-here"

# Where Files Live

**app.py / main.py**: main app entry and login/registration flow

**pages/**: multipage views (Data, Dashboard, Manage, Ask AI)

**app_model/**: database access, user/record logic, session helpers, and AI integration

**DATA/**: raw.csv source file and app.db SQLite database

**fetch_data.py & load_data.py**: data collection and database loading scripts

**tests/**: automated test suite


# Security & Data Safety

Passwords are hashed with bcrypt using random salts rather than stored in plain text.

Parameterized SQL queries (?) help prevent SQL injection on values, and column names are validated against allowed table columns before use.

# AI Usage Note

I used generative AI for brainstorming, debugging issues, and tidying up sections of my write-up, and reviewed and tested the code and text myself.
