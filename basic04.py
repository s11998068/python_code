str1 = "Hello World"
print(str1)
print(str1[1])
print(str1[2:7])
print(str1[2:])
print(str1*2)
print(f"Length of string={len(str1)}")

print("...1...")
for letter in str1 :
    print(f"{letter}")

print("...2...")
list_data = ['abcd',786,2.23 ,'john',70.2,786,786]
tinylist = [123,'joe']
print(list_data)
print(list_data[0:3])
print(list_data+tinylist)
print("...3...")
list_data[2] = "aaaa"
print(list_data)
print("...4...")
del list_data[1]
print(list_data)
print("...5...")
list_data.append('dddd')
print(list_data)
print("...6...")
list_data.insert(2,"eeee")
print(list_data)
print("...7...")
for e in list_data:
    print(e)