#changing the cases 
# v="Vivek katiyar"
# print(v.upper())
# print(v.lower())
# print(v.title())
# print(v.capitalize())

#removing the whitespace 
# print(v.strip())
# print(v.lstrip())
# print(v.rstrip())
# # print(v.title())
# # print(v.capitalize())
#  #finding and replacin
#  # 
# print(v.find("k"))
# print(v.find("i"))
# print(v.find("e"))
# print(v.find("t"))
# print(v.find("y"))
# print(v.find("r"))
 #split and joining 
vivek="Aplle, banana,Gauva,Mango"
fruits=vivek.split(",")
print(fruits)

new_vivek="--------".join(fruits)
print(new_vivek)
print(len(vivek))

name = "vivek"
age = 18
course="Maths hons"
college= "Delhi University"
adderess="Kanpur dehat"
print("My name is {}, i am {} year old , i am studying in {} in {} and i am from {}.".format(name,age,course,college,adderess))
print(f"My name is {name}, i am {age} year old , i am studying in {course} in {college} and i am from {adderess}.")