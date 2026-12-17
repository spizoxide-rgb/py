import os

def display(path):
    for item in os.listdir(path):
        fullpath = os.path.join(path, item)

        if os.path.isdir(fullpath):
            print(item, "- Folder")
            display(fullpath)
        else:
            print(item, "- File")


path = input("Enter folder path: ")
display(path)
