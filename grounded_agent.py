from rag import search_policies

def answer_question(question):
    results = search_policies(question)

    if not results:
        return "I don't have that information in our company policies. Let me connect you to a human agent."

    context = "\n".join([f"- {r['text']} (Source: {r['source']})" for r in results])

    return f"Based on our company policy:\n{context}"

if __name__ == "__main__":
    print("TicketPilot Support Agent (type 'quit' to stop)")
    while True:
        question = input("\nCustomer: ")
        if question.lower() == "quit":
            break
        print("\nAgent:", answer_question(question))
