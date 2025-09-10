# Input
name = str(input("Siapa namamu? : "))
age = int(input("Berapa usiamu? : "))
addres = str(input("Dimana alamatmu? : "))

print("Nama:", name)
print("umur:", age)

# Output
print('Halo semuanya nama saya', name, 'berumur', age, 'tahun',"saya tinggal di ", addres)
print(f'Halo semuanya nama saya {name} berumur {age} tahun saya tinggal di {addres}')
print('Halo semuanya nama saya %s berumur %d tahun saya tinggal di %s' % (name, age, addres))

print("="*30)
print("Temperature Calculator Program")
print("="*30)
