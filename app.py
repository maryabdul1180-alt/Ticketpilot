import os, json
from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI

app = FastAPI(title="TicketPilot")
client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

class Ticket(BaseModel):
    ticket_text: str

@app.get("/")
def home():
    return {"message": "TicketPilot is running"}

@app.post("/triage")
def triage(ticket: Ticket):
    prompt = f"""
    Classify this customer support ticket.
    Reply with JSON only, no other text:
    {{"category": "billing|delivery|technical|general",
      "priority": "low|medium|high",
      "draft_reply": "a polite reply to the customer",
      "confidence": 0.0}}
    Ticket: {ticket.ticket_text}
    """
    response = client.chat.completions.create(
        model="gemini-2.5-flash",
        messages=[{"role": "user", "content": prompt}]
    )
    result = json.loads(response.choices[0].message.content)
    risky = ["refund", "payment", "fraud", "legal", "chargeback"]
    result["escalate_to_human"] = (
        result["confidence"] < 0.70
        or any(word in ticket.ticket_text.lower() for word in risky)
    )
    return result
