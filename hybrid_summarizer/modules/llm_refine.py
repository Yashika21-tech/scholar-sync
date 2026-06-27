from modules.llm_client import call_llm


def refine_summary(text, audience="Teacher"):

    if audience == "Student":

        prompt = f"""
Summarize this research clearly for college students.

Rules:
- Maximum 3 concise sentences
- Slightly simpler wording
- Keep important concepts
- No textbook tone
- No examples
- No exercises

Research:
{text}
"""

    else:

        prompt = f"""
Write a concise professional research summary.

Rules:
- Maximum 4 sentences
- Formal tone
- Preserve technical meaning
- Mention contribution and application

Research:
{text}
"""

    return call_llm(prompt)
