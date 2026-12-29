# TicketPilot

My first tool-calling LLM call - Week 1 AI Engineer

## What it does
The LLM decides to call a Python function `get_order_status` instead of answering with text only.

Example question: "What is the status of order 123?"
The model calls `get_order_status(order_id="123")` and returns the ticket status.

## How to run
1. Get a free Groq API key
2. Install: `pip install groq`
3. Set your key: `GROQ_API_KEY`
4. Run: `python main.py`

## What I learned
- How to define a tool for an LLM
- How the model chooses a function and fills the arguments
- How to run the function in Python and get the result
