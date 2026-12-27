
print("Welcome to Cisco ThingQbator!")


computer = "Laptop"
operating_system = "Windows"
print("Device:", computer)
print("Operating System:", operating_system)


password_length = 10

if password_length >= 8:
    print("Password length is acceptable")
else:
    print("Password is too short")


filename = "sample.txt"

with open(filename, "w") as file:
    file.write("Cisco ThingQbator Week 1")

print("File created successfully")


with open(filename, "r") as file:
    print(file.read())
