# Difference between file modes:
# "w" (write mode) overwrites existing content or creates a new file if it doesn't exist.
# "a" (append mode) adds new data to the end of the file without deleting existing content.

# Step 2: Ask the user to enter three favorite foods
print("--- Enter Your 3 Favorite Foods ---")
food1 = input("Enter food 1: ")
food2 = input("Enter food 2: ")
food3 = input("Enter food 3: ")

# Step 3: Open foods.txt in write mode ("w") and write each food on its own line
with open("foods.txt", "w") as file:
    file.write(f"{food1}\n")
    file.write(f"{food2}\n")
    file.write(f"{food3}\n")

# Step 4: Open foods.txt in read mode ("r") and display contents
print("\n--- Current Contents of foods.txt ---")
with open("foods.txt", "r") as file:
    contents = file.read()
    print(contents)

# Step 5: Open foods.txt in append mode ("a") and add one more food
extra_food = input("Enter one more food to add: ")
with open("foods.txt", "a") as file:
    file.write(f"{extra_food}\n")

# Step 6: Open foods.txt in read mode again and display with line numbers
print("\n--- Final List with Line Numbers ---")
with open("foods.txt", "r") as file:
    for index, line in enumerate(file, start=1):
        print(f"{index}. {line.strip()}")