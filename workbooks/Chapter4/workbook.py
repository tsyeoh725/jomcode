title = " Hello ".strip()
valid = 1 <= len(title) <= 160
if valid:
    print("Ready")
else:
    print("Check title")

views = 2100
if views == 0:
    label = "New"
elif views < 100:
    label = "Growing"
else:
    label = "Popular"
print(label)



signed_in = True
user_id = "user-a" 
author_id = "user-a"
can_edit = signed_in and user_id == author_id
print(can_edit)
print(not signed_in)


image_path = "oiasjdoijsaod"
image_size_limit = 5000000 
image_size = 5000001
image_title = "Rick Roll"
verify_size = 1 <= int(image_size_limit) <=5000000

if image_path is None:
    print("No image")
    title = ""
if not title:
    print("Blank title")
print(image_path == title)


allow_publishing = valid and signed_in
print(allow_publishing)

if image_path is None:
    print("No Image")
    title = ""
else: 
    if image_size > 5000000:
        print("File too large")
    
    else:
        print(image_title)
        print(image_path)
        print(image_size)
