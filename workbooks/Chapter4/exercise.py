title = " Hello ".strip()
image_path = "oiasjdoijsaod"
image_size_limit = 5000000 
image_size = 5000000
image_title = "Rick Roll"
verify_size = 1 <= int(image_size_limit) <=5000000
valid = 1 <= len(title) <= 160
signed_in = True
user_id = "user-a" 
author_id = "user-a"
can_edit = signed_in and user_id == author_id
allow_publishing = valid and signed_in

if image_path is None:
    print("No Image")
    title = ""
elif image_size > 5000000:
    print("File too large")
else:
    print(image_title)
    print(image_path)
    print(f"{image_size/1000000}MB")