# def preview(text, limit=5):
#     return text.strip()[:limit]

# print(preview(" Hello world "))
# print(preview(" Hello world ", limit=8))

# def clean_fields(title, body):
#     return title.strip(), body.strip()

# title, body = clean_fields(" Hi ", " Welcome ")
# print(title)
# print(body)

# title = "Outside"
# def label():
#     title = "Inside"
#     return title

# print(label())
# print(title)

# def can_edit(user_id, author_id):
#     if user_id is None:
#         return False
#     return user_id == author_id

# print(can_edit(None, "a"))
# print(can_edit("a", "a"))


# title1 = "Python Tips"
# title2 = "   "
# title3 = "A" * 160
# title4 = "A" * 161
# title5 = "  Marketing Strategy  "

# def valid_title(text):
#     return 1 <=  len(text.strip()) < 160

# print(valid_title(title1))
# print(valid_title(title2))
# print(valid_title(title3))
# print(valid_title(title4))
# print(valid_title(title5))

title1 = "Python Tips"
title2 = "Marketing Strategy"
title3 = "Social Media"
title4 = "SEO Basics"

existing_titles = ["Web Development", "Data Analysis"]
titles = existing_titles
def  add_title(title, titles):
    if titles is   None:
        titles = []
    titles.append(title)
    return titles


print(add_title(title1, titles))
print(add_title(title2, titles))
print(add_title(title3, existing_titles))