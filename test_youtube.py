from youtube_service import search_youtube_courses

courses = search_youtube_courses("Docker")

for course in courses:
    print(course)