from app import triage, Ticket

test_tickets = [
    ("I was charged twice for my order", "billing"),
    ("My package has not arrived after 5 days", "delivery"),
    ("The app keeps crashing when I log in", "technical"),
    ("How do I change my delivery address?", "general"),
    ("I want a refund, this is fraud", "billing"),
    ("The rider said he delivered but I got nothing", "delivery"),
    ("I cannot reset my password", "technical"),
    ("What are your opening hours?", "general"),
    ("Payment failed but money left my account", "billing"),
    ("My order arrived damaged", "delivery"),
]

correct = 0
for text, expected in test_tickets:
    result = triage(Ticket(ticket_text=text))
    ok = result["category"] == expected
    correct += ok
    print(text, "| expected:", expected,
          "| got:", result["category"],
          "| escalate:", result["escalate_to_human"],
          "|", "PASS" if ok else "FAIL")

print(f"\nAccuracy: {correct}/{len(test_tickets)} = {correct/len(test_tickets):.0%}")
