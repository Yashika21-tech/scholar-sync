from modules.fetch_arxiv import fetch_papers
from modules.preprocess import preprocess_text
from modules.rank_sentences import rank_sentences
from modules.redundancy import remove_redundancy

from modules.llm_refine import refine_summary
from modules.student_features import (
    real_life_example,
)

import streamlit as st


@st.cache_data(ttl=3600)
def get_papers(query: str):

    return fetch_papers(query)


@st.cache_data(show_spinner=False)
def generate_all_output(
    paper: dict,
    mode: str = "medium",
    audience: str = "Teacher"
):

    # EXTRACTIVE STAGE

    sentences = preprocess_text(
        paper["summary"]
    )

    ranked = rank_sentences(sentences)

    num = {
        "short": 2,
        "medium": 3,
        "long": 5
    }.get(mode, 3)

    top_ranked = ranked[:num]

    filtered = remove_redundancy(
        [s for s, _ in top_ranked]
    )

    clean_sents = [
        s for s in filtered
        if len(s.split()) > 8
    ]

    base_text = " ".join(
        clean_sents
    ).strip()

    if not base_text:
        base_text = paper["summary"][:1200]

    # AI SUMMARY


    summary = refine_summary(
        base_text,
        audience
    )

    # TITLE

    title = paper["title"].lower()

    # STUDENT MODE

    if audience == "Student":

        # ETHICAL AI / CONTROL

        if (
            "control" in title
            or "ethical" in title
            or "responsibility" in title
            or "safety" in title
        ):

            hook = (
                "AI systems are starting to make important decisions in areas like "
                "self-driving cars and hiring.\n\n"
                "This research explores how humans can still stay responsible "
                "and in control when machines make those decisions."
            )

            quick = (
                "AI can make decisions quickly, but humans still need to guide "
                "and monitor those systems.\n\n"
                "The research focuses on building AI that remains safe, "
                "accountable, and under human control."
            )

            meme = (
                "It’s like using autopilot in an airplane.\n\n"
                "The system can assist with flying, but the pilot still stays "
                "responsible for the final decisions."
            )

            example = (
                "A self-driving car can automatically detect traffic and avoid "
                "obstacles, but a human driver must still take control during "
                "dangerous situations.\n\n"
                "This helps ensure safety and responsibility if something "
                "unexpected happens."
            )

        # GENERATIVE AI

        elif "ai" in title:

            hook = (
                "AI models are becoming capable of generating human-like responses "
                "and solving complex problems.\n\n"
                "This research explores how these systems can improve technology "
                "and information access."
            )

            quick = (
                "AI systems learn patterns from huge amounts of data.\n\n"
                "These models can generate smarter and more natural responses."
            )

            meme = (
                "It’s like teaching a computer by showing it millions of examples.\n\n"
                "Over time, it starts recognizing patterns on its own."
            )

            example = (
                "Apps like ChatGPT and recommendation systems use AI models "
                "to understand user input and provide relevant responses.\n\n"
                "This helps users get faster and more personalized information."
            )

        # MACHINE LEARNING

        elif "learning" in title:

            hook = (
                "Computers are getting better at recognizing patterns and "
                "making predictions.\n\n"
                "This research shows how machines improve through data-driven learning."
            )

            quick = (
                "Machine learning helps computers improve automatically using data.\n\n"
                "The more data they see, the smarter they become."
            )

            meme = (
                "It’s like practicing thousands of examples before an exam.\n\n"
                "The system learns from mistakes and improves over time."
            )

            example = (
                "Streaming platforms like Netflix use machine learning "
                "to recommend movies based on your watching history.\n\n"
                "This creates a more personalized user experience."
            )

        # DEFAULT

        else:

            hook = (
                "This research explores practical ideas that can improve "
                "real-world technology.\n\n"
                "It focuses on solving important problems using smarter systems."
            )

            quick = (
                "The study explains how technology can be improved using "
                "modern AI methods.\n\n"
                "The goal is to make systems more useful and efficient."
            )

            meme = (
                "It’s like upgrading from a basic calculator to a smart assistant.\n\n"
                "The system becomes more capable and helpful."
            )

            example = (
                "Modern applications like search engines and recommendation "
                "systems use similar technologies to improve user experience.\n\n"
                "These systems help users find accurate information faster."
            )

    # TEACHER MODE

    else:

        hook = ""
        quick = ""
        meme = ""

        example = real_life_example(summary)

    # INSIGHTS

    insights = []

    for sent, score in top_ranked:

        cleaned = sent.strip()

        if (
            len(cleaned.split()) > 8
            and cleaned not in insights
        ):

            insights.append(cleaned)

    insights = insights[:3]

    # QUESTIONS

    if audience == "Student":

        questions = [
            "How could this research affect real-world technology?",
            "What challenges could appear while using this system?"
        ]

    else:

        questions = [
            "What limitations exist in this proposed approach?",
            "How can this framework be improved further?"
        ]

    # RETURN

    return {
        "summary": summary,
        "hook": hook,
        "quick": quick,
        "insights": insights,
        "example": example,
        "questions": questions,
        "meme": meme,
        "top_sentences": top_ranked,
    }
