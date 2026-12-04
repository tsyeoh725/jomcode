from datetime import date


title = "Hello jomcode whats up"
views = 1200000000
published = True
image_path = None
print(type(title).__name__)
print(type(views).__name__)
print(type(published).__name__)
print(type(image_path).__name__)

print(title)
print(views)
print(published)
print(image_path)


task = "Complete jomcode  workbook"
due_date = date(2026, 12, 2)
task_status = "Done"
Score = 100

print(f"Task: {task}")
print(f"Due Date: {due_date}")
print(f"Task Status: {task_status}")
print(f"Score: {Score}")

print(type(task).__name__)
print(type(due_date).__name__)
print(type(task_status).__name__)
print(type(Score).__name__)

size_bytes = 1_500_000
size_mb = size_bytes / 1_000_000
print(size_mb)
print(2 + 3 * 4)
print((2 + 3) * 4)
print(23 // 5, 23 % 5)

title = " My Story "
clean_title = title.strip()
print(clean_title)
print(clean_title[:5])
print("Go"[:5])
print(f"{clean_title}: {len(clean_title)} characters")

first = "12"
second = "8"
print(first + second)
total = int(first) + int(second)
print(total)
print(f"{total} posts published")

print("Go"[:5])
print(int(first)+int(second))
print(f"Missing Image is {image_path}")


email = "  Ada@Example.com  "
size_bytes = 2500000
mb_size  = size_bytes / 1000000
title = " My  Story "

clean_email = email.strip()
print(clean_email.lower())
print(f"Size is {mb_size}MB")