# For loop with range
for i in range(5):
    print(i)

for i in range(5):
    print("Data science is easy!")

print("="*50)

for i in range(1, 5, 2):
    print("Data science is easy!")

word = "I want to master data science"
for letter in word:
    print(letter)

for m, n in enumerate(word):
    print(f"Index {m}. {n}")

for i in range(5, 1, -1):
    print("Sabar-Sadewok")

# Keyword control
for i in range(5):
    if i == 2:
        continue  # skip loop when i=2
    if i == 4:
        break     # stop loop when i=4
    print(i)

# While loop
count = 0
while count < 4:
    print("Semangat Sayang!")
    count += 1
