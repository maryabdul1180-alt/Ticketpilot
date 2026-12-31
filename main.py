import os
import json
from openai import OpenAI

client = 
OpenAI(api_key=os.environ.get("GEMINI_API_KEY")), base_url="https://generativelanguage.googleapis.com/v1beta/openai/"

ORDERS = {
    "ORD-1001": {"status": "in_transit", "item": "shoes", "days_since_delivery": None},
    "ORD-1002": {"status": "delivered", "item": "shoes", "days_since_delivery": 2},
    "ORD-1003": {"status": "delivered", "item": "bag", "days_since_delivery": 5},
    "ORD-1005": {"status": "delivered", "item": "blue bag", "days_since_delivery": 3},
    "ORD-1006": {"status": "cancelled", "item": "watch", "days_since_delivery": None},
    "ORD-1007": {"status": "processing", "item": "phone case", "days_since_delivery": None},
    "ORD-1008": {"status": "payment_failed", "item": "laptop stand", "days_since_delivery": None},
    "ORD-1010": {"status": "delivered", "item": "headphones", "days_since_delivery": 2},
    "ORD-1011": {"status": "in_transit", "item": "jacket", "days_since_delivery": None},
}

def get_order_status(order_id):
    order = ORDERS.get(order_id)
    if order is None:
        return {"error": "Order not found", "order_id": order_id}
    return {"order_id": order_id, **order}

def classify_ticket_category(category, reason):
    allowed = ["billing", "shipping", "bug", "other"]
    if category not in allowed:
        category = "other"
    return {"category": category, "reason": reason}

def check_refund_eligibility(order_id):
    order = ORDERS.get(order_id)
    if order is None:
        return {"eligible": False, "reason": "Order not found"}
    if order["status"] == "cancelled":
        return {"eligible": True, "reason": "Order was cancelled"}
    if order["status"] == "delivered" and order["days_since_delivery"] <= 14:
        return {"eligible": True, "reason": "Delivered within 14 days"}
    return {"eligible": False, "reason": "Not eligible under the 14 day policy"}

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_order_status",
            "description": "Look up the status of an order by its order ID",
            "parameters": {
                "type": "object",
                "properties": {"order_id": {"type": "string"}},
                "required": ["order_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "classify_ticket_category",
            "description": "Classify a support ticket into billing, shipping, bug, or other",
            "parameters": {
                "type": "object",
                "properties": {
                    "category": {"type": "string", "enum": ["billing", "shipping", "bug", "other"]},
                    "reason": {"type": "string"},
                },
                "required": ["category", "reason"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "check_refund_eligibility",
            "description": "Check if an order is eligible for a refund",
            "parameters": {
                "type": "object",
                "properties": {"order_id": {"type": "string"}},
                "required": ["order_id"],
            },
        },
    },
]

FUNCTIONS = {
    "get_order_status": get_order_status,
    "classify_ticket_category": classify_ticket_category,
    "check_refund_eligibility": check_refund_eligibility,
}

SYSTEM_PROMPT = """You are TicketPilot, a support triage agent.
For every ticket, first call classify_ticket_category.
If the ticket mentions an order ID, call get_order_status.
If the customer asks for a refund, also call check_refund_eligibility.
Only write the final reply after the tools have returned.
Keep the reply short, polite, and based only on the tool results.
Never invent an order status or a refund decision."""

def run_ticket(ticket):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Subject: {ticket['subject']}\n\n{ticket['body']}"},
    ]
    tools_called = []
    category = "unknown"

    for round_number in range(5):
        response = client.chat.completions.create(
            model="gemini-4-hydrogen",
            messages=messages,
            tools=TOOLS,
            tool_choice="auto",
        )
        message = response.choices[0].message

        if not message.tool_calls:
            return category, tools_called, message.content

        messages.append(message)
        for tool_call in message.tool_calls:
            name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments)
            result = FUNCTIONS[name](**arguments)
            tools_called.append(name)
            if name == "classify_ticket_category":
                category = result["category"]
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result),
            })

    return category, tools_called, "Stopped after 5 rounds without a final reply."

with open("tickets.json") as file:
    tickets = json.load(file)

for ticket in tickets:
    category, tools_called, reply = run_ticket(ticket)
    print(f"\n{ticket['id']} | category: {category} | tools: {tools_called}")
    print(f"Reply: {reply}")
