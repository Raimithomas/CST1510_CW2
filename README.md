A README tells anyone how to run your work. **Build.** Create `README.md` and change the parts in `< >`:

````
# CST1510 Data App

The app presents a COVID‑19 dataset of 230 countries, showing each country’s total cases, deaths, population, and continent along with summary statistics and continent‑wise row counts. It’s designed for researchers, analysts, journalists, students, or policymakers who need a quick, comparative view of the pandemic’s global impact.

**Data:** Health | COVID-19 by country | https://disease.sh/v3/covid-19/countries

## Run it

```
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put it in the database
streamlit run main.py       # start the app
```

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your key in it (never upload that file).

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | gets the data from the API |
| `load_data.py` | copies it into the database |
| `main.py`, `pages/` | the Streamlit app |
| `app_model/` | the code: database, users, data, login state, AI |