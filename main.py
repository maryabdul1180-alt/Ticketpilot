import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

with open("tickets.txt", "r", encoding="utf-8") as f:
    tickets = f.read().strip()

if not tickets:
    print("Babu tickets a tickets.txt")
else:
    response = client.chat.completions.create(
        model="gemini-2.5-flash",
        messages=[
            {"role": "system", "content": "Kai mataimaki ne na customer support. Ka amsa tickets cikin Hausa, a takaice kuma cikin ladabi."},
            {"role": "user", "content": f"Ka karanta wadannan tickets, ka ba da amsa ga kowanne:\n\n{tickets}"}
        ]
    )
    print(response.choices[0].message.content)
