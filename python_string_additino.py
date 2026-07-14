name = "dhoni"
age = 37

"""message = "captain plays even at the age of "
   expected_message = "captain dhoni plays even at the age of 32"""""

##below will throw error because you cannot concatenate string with integer
# message = "captain " + name + " plays even at the age of " + age
# print(message)


##use type casting method to add
# message = "captain " + name + " plays even at the age of " + str(age) #type casting
# print(message)

## below method used format string
# message = f"captain {name} plays even at the age of {age}"
# print(message)

# message = "captain {} plays even at the age of {}".format(name, age)
# print(message)

# message = "captain %s plays even at the age of %d"%(name, age)
# print(message)

# message = "captain %s plays even at the age of %d"%(name, age)
# print(message)

# message = "captain %s plays even at the age of %s"%(name, name)
# print(message)

# message = "captain %s plays even at the age of %s"%(age, age)
# print(message)

# message = "captain %d plays even at the age of %d"%(name, name)
# print(message)

# file_path = "c:\newscontent\tamil.txt"
# print(file_path)

# file_path = r"c:\newscontent\tamil.txt"
# print(file_path)