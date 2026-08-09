import os
import json

from dotenv import load_dotenv
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

load_dotenv()

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

DEFAULT_COURSES_FILE = "courses.json"

# Map common Gemini skill labels to courses.json keys and better search terms.
SKILL_ALIASES = {
    "js": (["React.js"], "React JS full course for beginners"),
    "javascript": (["React.js"], "JavaScript full course for beginners"),
    "react": (["React.js"], "React JS full course for beginners"),
    "react.js": (["React.js"], "React JS full course for beginners"),
    "reactjs": (["React.js"], "React JS full course for beginners"),
    "cloud platform": (["AWS", "Azure"], "AWS Azure cloud full course for beginners"),
    "cloud platforms": (["AWS", "Azure"], "AWS Azure cloud full course for beginners"),
    "cloud": (["AWS"], "AWS cloud full course for beginners"),
    "aws": (["AWS"], "AWS full course for beginners"),
    "azure": (["Azure"], "Microsoft Azure full course for beginners"),
    "docker": (["Docker"], "Docker full course for beginners"),
}

SEARCH_QUERIES = {
    "React.js": "React JS full course for beginners",
    "Docker": "Docker full course for beginners",
    "AWS": "AWS cloud full course for beginners",
    "Azure": "Microsoft Azure full course for beginners",
}


def resolve_skill(skill):
    normalized = skill.strip().lower()
    alias = SKILL_ALIASES.get(normalized)

    if alias:
        return alias[0], alias[1]

    keys = []

    if any(term in normalized for term in ("react.js", "reactjs", "react js")) or normalized in ("js", "javascript", "react"):
        keys.append("React.js")

    if "docker" in normalized:
        keys.append("Docker")

    if "aws" in normalized:
        keys.append("AWS")

    if "azure" in normalized:
        keys.append("Azure")

    if not keys and ("cloud platform" in normalized or "cloud platforms" in normalized):
        keys.extend(["AWS", "Azure"])

    if keys:
        if "AWS" in keys and "Azure" in keys:
            query = "AWS Azure cloud full course for beginners"
        else:
            query = SEARCH_QUERIES.get(keys[0], f"{skill} full course for beginners")

        return keys, query

    return [skill], f"{skill} full course for beginners"


def load_default_courses(skill):

    try:

        with open(DEFAULT_COURSES_FILE, "r", encoding="utf-8") as file:
            courses = json.load(file)

        fallback_keys, _ = resolve_skill(skill)
        merged_courses = []
        seen_urls = set()

        for key in fallback_keys:
            for course in courses.get(key, []):
                url = course.get("url")

                if url and url not in seen_urls:
                    merged_courses.append(course)
                    seen_urls.add(url)

        if merged_courses:
            return merged_courses[:6]

        return courses.get(skill, [])

    except Exception as e:

        print("Could not load default courses:", e)

        return []


def search_youtube_courses(skill):

    try:

        _, search_query = resolve_skill(skill)

        youtube = build(
            "youtube",
            "v3",
            developerKey=YOUTUBE_API_KEY
        )

        request = youtube.search().list(
            part="snippet",
            q=search_query,
            type="video",
            maxResults=3,
            order="relevance"
        )

        response = request.execute()

        courses = []

        for item in response.get("items", []):

            video_id = item["id"]["videoId"]
            snippet = item["snippet"]

            courses.append({
                "title": snippet["title"],
                "channel": snippet["channelTitle"],
                "url": f"https://www.youtube.com/watch?v={video_id}",
                "thumbnail": f"https://img.youtube.com/vi/{video_id}/hqdefault.jpg"
            })

        # YouTube returned no courses
        if not courses:
            print(f"No YouTube courses found for {skill}")
            return load_default_courses(skill)

        return courses

    except HttpError as e:

        print(f"YouTube API error for {skill}: {e}")

        # Quota exceeded
        if e.resp.status == 429:
            print("Using default courses.")

        return load_default_courses(skill)

    except Exception as e:

        print(f"YouTube/network error for {skill}: {e}")

        # No internet / API unavailable
        return load_default_courses(skill)