import random

subjects = ["Maths", "English", "Science", "History", "Geography", "French", "Art", "Music"]
random.shuffle(subjects)

output = ""
for i, subject in enumerate(subjects):
    if i < len(subjects) - 2:
        output += f"{subject}, "
    elif i == len(subjects) - 2:
        output += f"{subject} and "
    else:
        output += f"{subject}."

print(output)

