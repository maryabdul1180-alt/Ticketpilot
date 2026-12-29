import os
import json
from groq import Groq

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def get_order_status(order_id):
    orders = {
        "123": "Your ticket is confirmed. Seat 12A.",
        "456": "Your ticket is pending payment.",
    }
    return orders.get(order_id, "Order not found.")

tools = [{
    "type": "function",
    "function": {
        "name": "get_order_status",
        "description": "Get the status of a ticket order",
        "parameters": {
            "type": "object",
            "properties": {
                "order_id": {"type": "string"}
            },
            "required": ["order_id"]
        }
    }
}]

messages = [{"role": "user", "content": "What is the status of order 123?"}]

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=messages,
    tools=tools,
    tool_choice="auto"
)

message = response.choices[0].message
print("Model tool call:", message.tool_calls)

if message.tool_calls:
    tool_call = message.tool_calls[0]
    args = json.loads(tool_call.function.arguments)
    result = get_order_status(args["order_id"])
    print("Function result:", result)
