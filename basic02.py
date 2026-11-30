counter = 100
miles = 1000.0
name = "John"
flag1 = True
flag2 = False


print(type(counter))
print("counter=",counter)
print("counter="+str(counter))
print("name="+name)

print()
print("1"+".."*10)
score = 80
print(name+" score is:"+str(score))
print("%s的成績為%d" %(name,score))
print(name,score)
print(name,score,sep="&",end="\n")
print(name,score,sep="&",end=" ")
import math                        #新的耶~~~
print("PI=%f" %(math.pi))
print("PI=%10.3f" %(math.pi))

print("2"+".."*10)
print("{}的成績為{}".format(name,score))
print("PI={:10.3f}".format(math.pi))

print("3"+".."*10)
print(f"{name}的成績為{score}")
print(f"PI={math.pi:10.3f}")