import requests
import xml.etree.ElementTree as ET
import time

ARXIV_API = "http://export.arxiv.org/api/query"


def fetch_papers(query="machine learning", max_results=5):

    params = {
        "search_query": f"all:{query}",
        "start": 0,
        "max_results": max_results,
        "sortBy": "relevance",
        "sortOrder": "descending"
    }

    headers = {
        "User-Agent": "SmartResearchAssistant/1.0"
    }

    last_error = "Unknown error"

    for attempt in range(3):

        try:

            response = requests.get(
                ARXIV_API,
                params=params,
                headers=headers,
                timeout=(5, 15)
            )

            response.raise_for_status()

            if not response.text.strip():
                raise Exception("Empty response")

            papers = parse_response(response.text)

            if papers:
                return papers

            raise Exception("No papers parsed")

        except requests.exceptions.Timeout:
            last_error = "Request timeout"

        except requests.exceptions.ConnectionError:
            last_error = "Connection error"

        except ET.ParseError:
            last_error = "XML parse error"

        except Exception as e:
            last_error = str(e)

        time.sleep(1)

    # fallback papers instead of crashing app

    return [
        {
            "title": "Unable to fetch papers",
            "summary": (
                "arXiv API is temporarily unavailable. "
                "Please try another query later."
            )
        }
    ]


def parse_response(content):

    root = ET.fromstring(content)

    ns = {
        "atom": "http://www.w3.org/2005/Atom"
    }

    papers = []

    for entry in root.findall("atom:entry", ns):

        try:

            title = entry.find("atom:title", ns)
            summary = entry.find("atom:summary", ns)

            if title is None or summary is None:
                continue

            papers.append({
                "title": clean_text(title.text),
                "summary": clean_text(summary.text),
            })

        except Exception:
            continue

    return papers


def clean_text(text):

    if not text:
        return ""

    return (
        text
        .replace("\n", " ")
        .replace("\r", " ")
        .strip()
    )
