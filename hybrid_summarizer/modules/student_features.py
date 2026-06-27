from modules.llm_client import call_llm


def real_life_example(text):

    return call_llm(f"""
Give one realistic real-world example.

Rules:
- Maximum 2 complete sentences
- Practical and modern
- No hypothetical scenarios
- No numbering

Research:
{text}
""")
