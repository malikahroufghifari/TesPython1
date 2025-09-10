# Casting = mengubah (convert) sebuah nilai dari satu tipe data ke tipe data lain. 
# Di Python ada fungsi built-in untuk ini: int(), str(), float(), bool(), dll.

# cast from str to int
str_numbers = "456"
str_numbers_to_int = int(str_numbers)
print("Sebelum casting :", str_numbers, ", tipe datanya adalah", type(str_numbers))
print("Setelah casting  :", str_numbers_to_int, ", tipe datanya menjadi", type(str_numbers_to_int))

# casting from int to str
integer = 12345
integer_to_str = str(integer)
print("Sebelum casting :", integer, ", tipe datanya adalah", type(integer))
print("Setelah casting  :", integer_to_str, ", tipe datanya menjadi", type(integer_to_str))

# casting from int to bool
num_int = 1
num_bool = bool(num_int)
print(num_bool, type(num_bool))
num_int = 0
num_bool = bool(num_int)
print(num_bool, type(num_bool))

# casting from float to int
angka_float = 3.99
angka_int = int(angka_float)  # desimal dibuang, bukan dibulatkan
print("Sebelum casting :", angka_float, ", tipe datanya adalah", type(angka_float))
print("Setelah casting :", angka_int, ", tipe datanya menjadi", type(angka_int))

# casting from int to float
angka_bulat = 10
angka_float = float(angka_bulat)
print("Sebelum casting :", angka_bulat, ", tipe datanya adalah", type(angka_bulat))
print("Setelah casting :", angka_float, ", tipe datanya menjadi", type(angka_float))

