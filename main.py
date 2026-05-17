import os


with open("sample.txt", "w") as file:
    file.write("Hello, my name is Atharva. I am learning coding, specificallyPython file handling.")


with open("sample.txt", "r") as file:
    content = file.read()
    words = content.split()

    for word in words:
        print(word)

if os.path.exists("My_File.txt"):
    print("My_File exists")
else:
    print("My_File does not exist")


if not os.path.exists("My_File.txt"):
    with open("My_File.txt", "w") as file:
        file.write("Hello, my name is Atharva. I am learning Python file handling.")


if os.path.exists("sample_doc.txt"):
    os.remove("sample_doc.txt")
    print("sample_doc deleted")
else:
    print("sample_doc does not exist")