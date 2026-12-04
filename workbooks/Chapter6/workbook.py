# titles = ["Hello", "Launch"]
# for number, title in enumerate(titles, start=1):
#     print(f"{number}. {title}")


# posts = [{"title": "Hello", "views": 2},
#     {"title": "Launch", "views": 12}]
# popular = [p["title"].upper() for p in posts
#     if p["views"] >= 2]
# print(popular)

# attempt = 0
# while attempt < 3:
#     attempt += 1
#     print(f"Attempt {attempt}")


# views = [3, 0, 7]
# total = 0
# for value in views:
#     total += value
# print(total)
# for value in views:
#     if value == 0:
#         print("Unviewed post found")
#         break


# titles = [
#     "Python Tips",
#     "Marketing Strategy",
#     "Python for Beginners",
#     "Social Medipya"
# ]
# search_text = "py"
# for title in titles:
#     if search_text in title.lower():
#         print(title)

posts = [
    {"title": "Python Tips", "author": "Ada"},
    {"title": "Marketing Strategy", "author": "Lin"},
    {"title": "Python for Beginners", "author": "Ada"},
    {"title": "Social Media", "author": "John"},
    {"title": "SEO Basics", "author": "Lin"},
    {"title": "Digital Marketing", "author": "Ada"},
    {"title": "Web Development", "author": "John"},
    {"title": "Data Analysis", "author": "Ada"},
]
counts = {}
for post in posts:
    author = post["author"]
    counts[author] = counts.get(author, 0) + 1

print(counts)