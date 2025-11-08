try:
    import pandas as pd
except ImportError:
    raise ImportError("pandas is not installed. Run 'pip install pandas'.")

from fastapi import FastAPI, Response
from fastapi.middleware.cors import CORSMiddleware
import re
import uvicorn

def load_sales_data(filepath):
    import json
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    df = pd.DataFrame(data)
    df.columns = [c.strip().lower() for c in df.columns]
    for col in df.columns:
        if df[col].dtype == object:
            df[col] = df[col].astype(str).str.strip()
    if "sales" in df.columns:
        df["sales"] = pd.to_numeric(df["sales"], errors="coerce")
    return df



df = load_sales_data("q-fastapi-llm-query.json")

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
EMAIL = "24f2004829@ds.study.iitm.ac.in"

def answer_query(q):
    q = q.strip().lower()

    m = re.match(r"what is the total sales of ([a-z ]+) in ([a-z ]+)\?", q)
    if m:
        product = m.group(1).title()
        city = m.group(2).title()
        subset = df[(df["product"].str.title() == product) & (df["city"].str.title() == city)]
        total = subset["sales"].sum()
        return str(int(total)) if not pd.isna(total) else "0"

    m = re.match(r"how many sales reps are there in ([a-z ]+)\?", q)
    if m:
        region = m.group(1).title()
        subset = df[df["region"].str.title() == region]
        count = subset["rep"].nunique()
        return str(int(count))

    m = re.match(r"what is the average sales for ([a-z ]+) in ([a-z ]+)\?", q)
    if m:
        product = m.group(1).title()
        region = m.group(2).title()
        subset = df[(df["product"].str.title() == product) & (df["region"].str.title() == region)]
        avg = subset["sales"].mean()
        return str(round(avg, 2)) if not pd.isna(avg) else "0"

    m = re.match(r"on what date did ([a-z .]+) make the highest sale in ([a-z ]+)\?", q)
    if m:
        rep = m.group(1).title()
        city = m.group(2).title()
        subset = df[(df["rep"].str.title() == rep) & (df["city"].str.title() == city)]
        if not subset.empty:
            idxmax = subset["sales"].idxmax()
            return str(subset.loc[idxmax, "date"])
        else:
            return "Not found"

    return "Question pattern not recognized or no answer found."

@app.get("/query")
def get_answer(q: str, response: Response):
    response.headers["X-Email"] = EMAIL
    answer = answer_query(q)
    return {"answer": answer, "email": EMAIL}

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
