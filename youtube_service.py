import os
import json

from dotenv import load_dotenv
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

load_dotenv()

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

DEFAULT_COURSES_FILE = "courses.json"


def load_default_courses(skill):

    try:

        with open(DEFAULT_COURSES_FILE, "r", encoding="utf-8") as file:
            courses = json.load(file)

        return courses.get(skill, [])

    except Exception as e:

        print("Could not load default courses:", e)

        return []


def search_youtube_courses(skill):

    try:

        youtube = build(
            "youtube",
            "v3",
            developerKey=YOUTUBE_API_KEY
        )

        request = youtube.search().list(
            part="snippet",
            q=f"{skill} full course for beginners",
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