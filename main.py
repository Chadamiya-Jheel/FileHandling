from pathlib import Path
def showfileMenu():
    path = Path('')
    items = list(path.rglob('*'))
    for i, items in enumerate(items):
        print(f"{i+1}:{items}")

def createFile():
    try:
        showfileMenu()
        name = input("enter the name of the file you want to create: ")
        p = Path(name)
        if not p.exists():
            with open(p,"w") as fs:
                data = input("enter the data you want to write in the file: ")
                fs.write(data)
            print(f"{name} file created successfully")
        else:
            print(f"{name} file already exists")    
    except Exception as err:
        print(f"An error occurred: {err}")

def readfile():
    showfileMenu()
    try:
        name = input("enter the name of the file you want to read: ")
        p= Path(name)
        if p.exists():
            with open(p,"r") as fs:
                data = fs.read()
                print(f"Data in {name} file is: \n{data}")
                print(f"{name} file read successfully")
        else:
            print(f"{name} file does not exist")
    except Exception as err:
        print(f"An error occurred: {err}")

def updatefile():
    showfileMenu()
    name = input("enter the name of the file you want to update: ")
    p =Path(name)
    try:
        if p.exists():
            with open(p,"a") as fs:
                data = input("enter the data you want to append in the file: ")
                fs.write(data)
            print(f"{name} file updated successfully")
    
        else:
            print(f"{name} file does not exist")
    except Exception as err:
        print(f"An error occurred: {err}")

def deletefile():
    showfileMenu()
    name = input("enter the name of the file you want to delete: ")
    p = Path(name)
    try:
        if p.exists():
            p.unlink()
            print(f"{name} file deleted successfully")
        else:
            print(f"{name} file does not exist")
    except Exception as err:
        print(f"An error occurred: {err}")

print("Press 1 for creating a file")
print("Press 2 for reading a file")
print("Press 3 for updating a file")
print("Press 4 for deleting a file")

check = int(input("enter your choice: "))

if check == 1:
    createFile()
elif check == 2:
    readfile()
elif check == 3:
    updatefile()
elif check == 4:
    deletefile()