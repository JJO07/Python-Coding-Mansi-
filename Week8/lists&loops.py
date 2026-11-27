import random

# list of school subjects
subjects = ["Maths", "English", "Science", "History", "Geography", "French", "Art", "Music"]

# shuffle the list
random.shuffle(subjects)

# build the string using a loop
output = ""
for i in range(0, len(subjects)):
    if i == len(subjects) - 1:
        output = f"{output}{subjects[i]}."
    elif i == len(subjects) - 2:
        output = f"{output}{subjects[i]} and "
    else:
        output = f"{output}{subjects[i]}, "

print(output)
