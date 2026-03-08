id1 = input("Enter first student ID: ")
id2 = input("Enter second student ID: ")
id3 = input("Enter third student ID: ")

with open("student_info.txt", "w") as file:
    file.write(f"{id1}\n")
    file.write(f"{id2}\n")
    file.write(f"{id3}\n")

id4 = input("Enter fourth student ID: ")
id5 = input("Enter fifth student ID: ")
id6 = input("Enter sixth student ID: ")
id7 = input("Enter seventh student ID: ")

with open("student_info.txt", "a") as file:
    file.write(f"{id4}\n")
    file.write(f"{id5}\n")
    file.write(f"{id6}\n")
    file.write(f"{id7}\n")


with open("student_info.txt", "r") as file:
     for line in file:
         print(line.strip())