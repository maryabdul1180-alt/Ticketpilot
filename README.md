## Internship

This project was built during the remote [AI engineer internship](https://www.skill-me-intern.in/internships/ai-engineer?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe AI engineer internship](https://img.shields.io/static/v1?label=SkillMe&message=AI%20engineer%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=5126)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=5126## Week 3: RAG Knowledge Base
Added a retrieval system so the agent answers only from company policies.
- Created 4 policy files in `policies/`: refund, shipping, account, warranty
- Built `rag.py` to search policies and return the most relevant lines with sources
- Built `grounded_agent.py` that refuses to answer when no policy matches
- Tested with refund and shipping questions (correct) and an out-of-scope question (correctly refused)# TicketPilot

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
## Internship

This project was built during the remote [AI engineer internship](https://www.skill-me-intern.in/internships/ai-engineer?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe AI engineer internship](https://img.shields.io/static/v1?label=SkillMe&message=AI%20engineer%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=5126)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=5126## Internship

This project was built during the remote [AI engineer internship](https://www.skill-me-intern.in/internships/ai-engineer?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe AI engineer internship](https://img.shields.io/static/v1?label=SkillMe&message=AI%20engineer%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=5126)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=5126