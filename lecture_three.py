# marks1 = 94.4
# marks2 = 87.5
# marks3 = 95.2
# marks4 = 66.4
# marks5 = 45.1

# marks = [94.4, 87.5, 95.2, 66.4, 45.1 ]
# print(marks)
# print(type(marks))
# print(marks[0])
# print(marks[1])
# print(len(marks))


# student = ["karan", 95.4, 17, "Delhi"]
# print(student[0])
# student[0] = "arun"
# print(student)

# marks = [85, 94, 76, 63, 48]
# print(marks[1:4])
# print(marks[4:])
# print(marks[1:])
# print(marks[-3: -1])

# list = [2, 1, 3]
# list.append(4)
# print(list.sort(reverse=True))
# print(list)  #mutation the list change kar sakte hai


# list = ['a', 'd', 'e', 'f', 'c', 'b']
# # print(list.sort())
# list.reverse()
# print(list)



# list = [2, 1, 3]
# list.insert(1,5)    # 1 index per 5 add kiya hai
# list.pop(2)    #indexing se delete karta hai 
# print(list)

# tup = (2, 1, 3, 1)
# print(tup[0])
# print(tup[1])
# tup[0] = 5   #immutable assingment karna allow nahi hai isme add nahi kar sakte list me kar sakte hai

# tup = (1, 2, 3, 2, 4)
# print(tup)
# print(type(tup))
# print(tup[1:3])
# print(tup.index (2))  #ye 2 element jo output me hai vo index niklega
# print(tup.count(2))   #isme 2 kitni bar aya count karke bataega

#--------QUESTION 1 WAP TO ASK THE USER TO ENTER NAMES OF THEIR 3 FAVOURITE MOVIES & STORE THEM IN A LIST.------

# movies =[]
# movie1 =input("enter the 1st movie: ")
# movie2 =input("enter the 2nd movie: ")
# movie3 =input("enter the 3rd movie: ")

# movies.append(movie1)
# movies.append(movie2)
# movies.append(movie3)
# print(movies)


# #dusra tarika karne ka
# movies =[]
# movie =input("enter the 1st movie: ")
# movies.append(movie)
# movie =input("enter the 2nd movie: ")
# movies.append(movie)
# movie =input("enter the 3rd movie: ")
# movies.append(movie)
# print(movies)

# #tisra  tarika karne kab
# movies =[]
# movies.append(input("enter the 1st movie: "))
# movies.append(input("enter the 2nd movie: "))
# movies.append(input("enter the 3rd movie: "))
# print(movies)

#-------QUESTION 2 WAP TO CHECK IF A LIST CONTAINS A PALINDROME OF ELEMENTS.(HINT: US COPY()METHOD)-------
list1 = ["m", "a", "a", "m", "p"]


copy_list1 = list1.copy()
copy_list1.reverse()

if(copy_list1 == list1):
    print("palindrome")
else:
  print("NOT palindrome")


# -------WAP to count the number of student A grade in folowing tuple.------
grade = ("C", "D", "A", "A", "B", "B", "A")
print(grade.count("A"))

#-----------Store the above in a list & sort them from "A" to "D"
grade = ["C","D","A", "A", "B", "B", "A"]
grade.sort()
print( )

