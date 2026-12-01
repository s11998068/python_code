dict1 ={"name":"john",'code':5734,'dept':'sales'}
print(dict1)
dict1['one'] = "this is one"
print(dict1)

print("...1...")
dict2 = {}
dict2['one'] = 'one'
dict2[2] = 'two'
print(dict2)

print("...2...")
print(dict1['name'])

print("...3...")
# print(dict1['sample]) error
print(dict1.get('sample'))  #預設None
print(dict1.get('sample',"No"))  #類似add
dict1['name'] = 'Bill'
print(dict1)
del dict1['name']
print(dict1)

print("...4...")
for key in dict1:
    print(key)
    print(dict1[key])

for each in dict1:
    print(f"{each}->{dict1[each]}")

for item in dict1.items():
    print(item)
    print(f"{item[0]} -> {item[1]}")

for key,value in dict1.items():
    print(f"{key} ->{value}")