# import random

# # Step 1: Create and write random numbers into file
# with open("data.txt", "w") as f:
#     for _ in range(5):
#         num = random.randint(1, 100)
#         f.write(str(num) + "\n")

# print("✅ 5 random numbers written into data.txt")

# # Step 2: Read numbers and calculate sum
# total = 0
# with open("data.txt", "r") as f:
#     for line in f:
#         total += int(line.strip())

# print("📂 Sum of numbers in file:", total)


# import random

# # Step 1: Write 10 random even numbers into file
# with open("even_numbers.txt", "w") as f:
#     for _ in range(10):
#         num = random.randint(1, 100)  # random number between 2–100
#         if num % 2 != 0:  # make sure it's even
#             num += 1
#         f.write(str(num) + "\n")

# print("✅ 10 random even numbers written into even_numbers.txt")

# # Step 2: Read numbers and find the largest
# largest = None
# with open("even_numbers.txt", "r") as f:
#     for line in f:
#         num = int(line.strip())
#         if largest is None or num > largest:
#             largest = num

# print("🔹 Largest even number from file:", largest)




# Step 1: Write 5 friends' names into file
with open("friends.txt", "w") as f:
    friends = ["Amit", "Rahul", "Deepak", "Vikram", "Priya"]
    for name in friends:
        f.write(name + "\n")

print("✅ 5 friends' names written into friends.txt")

# Step 2: Read names and print in reverse order
with open("friends.txt", "r") as f:
    names = f.readlines()  # read all lines into list

names = [name.strip() for name in names]  # remove newlines
names.reverse()  # reverse the list

print("🔹 Friends in reverse order:")
for name in names:
    print(name)

  