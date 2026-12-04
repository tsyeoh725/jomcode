# # # from pathlib import Path
# # # path = Path("posts") / "draft.json"
# # # print(path.name)
# # # print(path.suffix)


# # class Post:
# #     def __init__(self, title: str):
# #         self.title = title.strip()
# #     def preview(self) -> str:
# #         return self.title[:4]

# # post = Post(" Hello world ")

# # print(post.preview())

# class Post:
#     def preview(self):
#         return "Hello"

# post1 = Post()
# post2 = Post()

# print(post2.preview())

# print(__name__)

# post = {
#     "title": " Hi ",
#     "content": "Learning Python"
# }

# def title_call(post: dict[str, str]) -> str:
#     return post["title"].strip()


# print(title_call(post))

class Counter:
    def __init__(self):
        self.count = 0

    def increment(self):
        self.count += 1


counter1 = Counter()
counter2 = Counter()

counter1.increment()
counter1.increment()

print(counter1.count)
print(counter2.count)