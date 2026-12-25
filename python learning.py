#WAP to ask the user to enter names of their 3 favourite fruits and store them in a list. 
fruit1 = input("enter your first favourite fruit: ")
fruit2 = input("enter your second favourite fruit: ")
fruit3 = input("enter your third favourite fruit: ")
fruits = [fruit1, fruit2, fruit3]
print("Your favourite fruits are:", fruits)




#wap to check if a list contains a palindrome of elements   
list1 = [1, 2, 1]

copy_list1 = list1.copy()
copy_list1.reverse()

if(copy_list1 == list1):
    print("palindrome")
else:
    print("not palindrome")


#WAP tp count the number of students with the "A" grade in the following tuple.
grade = ("A", "C", "A", "B","A", "D", "B")
print(grade.count("A"))


#store the above list in a list and store them from "A" to "D".

grade = ["A", "C", "A", "B","A", "D", "B"]

print(grade.sort())
print(grade)