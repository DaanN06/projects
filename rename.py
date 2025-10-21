import os
import datetime

dir = input("Current dir? (Y/N): ")

if dir.lower() == 'y':
    dir = os.path.dirname(__file__)
else:
    while True:
        dir = input("Enter the directory path: ")
        if os.path.isdir(dir):
            break
        else:
            print("Invalid directory. Please try again.")

add_name = input("Do you want to add a standard name? (Y/N): ")
if add_name.lower() == 'y':
    naam_basis = input("Enter the standard name (without number or extension): ")
else:
    naam_basis = "file"

add_date = input("Do you want to add a date? (Y/N): ")
if add_date.lower() == 'y':
    curdate = input("Do you want to add the current date? (Y/N): ")
    if curdate.lower() == 'y':
        datum = datetime.datetime.now().strftime("%d-%m-%Y")
        print(f"Using current date: {datum}")
    else:
        datum = input("what date? (e.g., 20-10-2025): ")
    naam_basis = naam_basis + "_" + datum

add_index = input("Do you want to add an index? (Y/N) (watch out, data may be lost, if 2 names are the same only the last one will be kept): ")
if add_index.lower() == 'y':
    add_index = True
else:
    add_index = False

if naam_basis == "" and not add_index:
    print("No changes made. Exiting.")
    exit()
elif not add_index:
    file_list = os.listdir(dir)

    for index, file in enumerate(file_list, start=1):
        if file != "namechanger.py":
            old_path = os.path.join(dir, file)

            ext = os.path.splitext(file)[1]

            new_name = f"{naam_basis}{ext}"
            new_path = os.path.join(dir, new_name)

            os.rename(old_path, new_path)
            print(f"Renamed {old_path} → {new_path}")
else:
    file_list = os.listdir(dir)

    for index, file in enumerate(file_list, start=1):
        if file != "namechanger.py":
            old_path = os.path.join(dir, file)

            ext = os.path.splitext(file)[1]

            new_name = f"{naam_basis}_{index}{ext}"
            new_path = os.path.join(dir, new_name)

            os.rename(old_path, new_path)
            print(f"Renamed {old_path} → {new_path}")

print(f"Done! Renamed {len(file_list)} files.")
