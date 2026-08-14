# info = {
#    "subjects" : ["python", "C", "java"],
#    "key" : "values",
#    "name" : "college",
#    "learning" : "coding",
#    "topics" : ("dict","self"),
#    "age" : 35,
#    "is_adult" : True, 
#    "marks" : 94.4,
#     12.99 : 96.4,
# }
# null_dict = {}
# null_dict["name"] = "college"
# print(null_dict)

# info["name"] = "ayush"  #overwrite
# info["surname"] = "baghel"
# print(info)


# ye particular print karta hai
# print(info["name"])
# print(info["topics"])
# print(info["subjects"])
# print(info["age"])


# student = {
#     "name" : "ayush baghel",
#     "subjects" : {
#     "phy" :98,
#     "chem" :96,
#     "math" :94
#     }
# }

#nested dictionary 
# print("student")

# print(student["subjects"] ["chem"])
# print(student.keys())
# print(len(student))
# print(list(student.keys()))
# print(len(list(student.keys())))
# print(student.values())
# print(list(student.values()))
# print(list(student.items()))
# pairs = list(student.items())
# print(pairs[0])
# new_dict ={"city" : "delhi", "age" : "18"}
# student.update(new_dict)
# print(student)
# print(student["name2"]) #error
# new_dict. yha se check kar sakte hai method

# print(student.get("name2"))   #no error -> None


# print("hi")
# print("welcome to")
# print("college")
# print("we are learning")
# print("codding")
# print("AFTER")
# print("BEFORE")

collection = {1, 2, 2, 2,  "hellow", "world", "world", 4}

print(collection)
print(type(collection))
print(len(collection))   #total number of items

collection = set()
collection.add(1)
collection.add(2)
collection.add("college")
collection.add((1, 2, 3))

collection.add([1, 2, 3])
print(collection)



# collection.clear()
# print(len(collection))
# collection = ("Hello World") 
# print(collection.pop())
# print

collection = {"hellow","collage","world","codding"}

print(collection.pop())
print(collection.pop())