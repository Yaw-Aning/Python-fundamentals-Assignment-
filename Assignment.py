''' section 1 
Q 1
'''
market_list =["Yam", "Tomato", "Onion"]
market_list.insert(3,"Fish")
print(market_list)

# Q 2
Given_grades=[80, 90, 70]
Given_grades.insert(1, 85)
print(Given_grades)

#Q 3
gadgets=["Laptot", "Phone", "Tablet", "Phone"]
gadgets.remove("Phone")
print(gadgets)

#Q 4
colors=["Red", "Blue", "Green"]
del colors

#Q 5
votes=["Yes", "No", "Yes", "Yes", "No"]
vote= votes.count("Yes")
print(vote)

#Q 6
alphabets=["a", "b", "c", "d", "e", "f"]
print(alphabets[2 : 5])

# Q 7 
students=["kofi", "Ama", "Yaw"]
students.reverse()
print(students)

# Q 8
list_a= [1,2]
list_b=[3,4]
list_a.extend(list_b)
print(list_a)

# Q 9
Cities=["Accra", "Kumasi", "Tamale"]
Cities.remove (Cities[2])
Cities.insert(2, "removed_city")
print(Cities)

#Q 10
list_items=["Pen", "Ruler", "Eraser"]
index = list_items.index("Ruler")
print(index)

'''
Section 2
Q 1
'''
# student_info=("Araba", 20)
# student= student_info[20]= 21
# print(student)

# Q 2
tup = (1,2,3)
tup_list=list(tup)
tup_list.append(4)
tup = tuple(tup_list)
print(tup)

# Q 3 
Given_data= (10, 20, 10, 30, 10)
num_tuple = tuple(Given_data)
count= num_tuple.count(10)
print(count)

# Q 4 
Colors= ("Red", "Blue", "Green")
index = Colors.index("Blue")
print(index)

# Q 5
coords= (5.6, -0.1)
lat, Ion= coords
print(lat)
print(Ion)

# Q 6 
nest = []
nest.append((5, 10))
print(len(nest))

# Q 7
Given_numbers = (10, 20, 30, 40, 50)
slice = Given_numbers[-2:]
print(slice)
 
 #Q8
my_list = [1, 2]
my_list.extend((3, 4))
print(my_list)

#Q9
# #commented this for the rest of the code to run.
#my_tup = (4, 8, 2)
#del my_tup                                                                 
#print(my_tup)

#10
x = (5)
y = (5,)               
print(type(x))
print(type(y))
