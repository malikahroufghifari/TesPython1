# Using If-Else
try:
    your_GPA = float(input("Berapa nilai bahasa inggrismu? : "))
    if 100 >= your_GPA >= 95:
        print(f"Wahhh!! Sangat bagus! Congratulations {your_GPA}")
    elif 85 <= your_GPA < 95:
        print(f"Bagus! {your_GPA}")
    elif 75 <= your_GPA < 85:
        print("Cukup bagus!")
    elif your_GPA < 75:
        print("Yuk pelajari lagi!")
    else:
        print("Invalid GPA")
except:
    print("Please enter a valid GPA")
