from modules.llm_client import call_llm

def extract_insights(summary, audience="Teacher"):

    if audience == "Student":

        prompt = f"""
Write 3 short simple insights.

Rules:
- One sentence each
- Easy wording
- Complete sentences only
- No numbering
- No explanations

Summary:
{summary}
"""

    else:

        prompt = f"""
Write 3 concise professional insights.

Rules:
- One sentence each
- Technical wording
- Complete sentences only
- No numbering

Summary:
{summary}
"""

    return call_llm(prompt)
