# LLM-Driven Analytics for DataWise

A small FastAPI service that answers natural-language queries about sales data using an LLM-powered interface.

This repository exposes a single HTTP endpoint that accepts a natural language query and returns a JSON response containing the LLM answer and an email address as required by the assignment portal.

---

## Features / Overview

- Query your sales dataset (e.g., `paste.txt`, `q-fastapi-llm-query.json`) using natural language.
- Lightweight FastAPI server with a single /query endpoint.
- Sets an `X-Email` response header and also returns an `email` field in the JSON response (required by the assignment portal).

---

## Requirements

- Python 3.8 or newer is recommended
- All Python dependencies are listed in `requirements.txt`

Install the dependencies:

pip install -r requirements.txt

---

## Files / Dataset

Place your dataset file (for example `q-fastapi-llm-query.json`) in the project folder, or update the code to point to the dataset path you are using.

If you change the filename or path, update the dataset reference in the application code before running.

---

## Running the FastAPI Server

Start the server with uvicorn (from the project root):

uvicorn main:app --reload

By default the server will be available at:
http://127.0.0.1:8000

Interactive OpenAPI docs are available at:
http://127.0.0.1:8000/docs

---

## API Endpoint

GET /query

Query parameters:
- q (required) — The natural language question to ask about the dataset.

Example:
http://127.0.0.1:8000/query?q=What%20is%20the%20total%20sales%20of%20Ball%20in%20Vacaville%3F

cURL example:

curl "http://127.0.0.1:8000/query?q=What%20is%20the%20total%20sales%20of%20Ball%20in%20Vacaville%3F"

---

## Example JSON Response

{
  "answer": "278",
  "email": "24f2004829@ds.study.iitm.ac.in"
}

The server also sets an `X-Email` HTTP response header containing the same email address.

---

## TDS Portal Submission

When submitting this assignment to the TDS portal, include the following URL as the submission endpoint:

http://localhost:8000/query

(Ensure your server is running and reachable from the environment used by the portal.)

---