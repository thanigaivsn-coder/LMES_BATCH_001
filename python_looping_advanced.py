# var = ["dhoni","ashwin","rahul","hello"]
# for x in enumerate(var):
#     print(x)

# var = ["dhoni","ashwin","rahul","hello"]
# for x , y in enumerate(var):
#     print(x)
#     print(y)

# var = ["dhoni","ashwin","rahul","hello"]
# for index, data in enumerate(var):
#     print(index)
#     print(data)

# var = ["dhoni","ashwin","rahul","hello"]
# for index, data in enumerate(var):
#     if index%2 == 0:
#         print(data)

# var = ["dhoni","ashwin","rahul","hello"]
# for index, data in enumerate(var):
#     if index%2 == 0:
#         var.pop(index)
# print(var)

# var = ["dhoni","ashwin","rahul","hello"]
# for index, data in enumerate(var):
#     if index%2 == 0:
#         var.remove(data)
# print(var)

# var = ["dhoni","ashwin","rahul","hello"]
# a = var #shallow copy
# print(var)
# print(a)
#
# a[0] = "zaheerkhan"
# print("after index change")
#
# print(var)
# print(a)

# var = ["dhoni","ashwin","rahul","hello"]
# a = var[:] #deep copy
# print(var)
# print(a)
#
# a[0] = "zaheerkhan"
# print("after index change")
#
# print(var)
# print(a)

# var = "dhoni"
# age = 37
# message = "captain plays at age of "
#
# # message1 = "captain " + var +" plays at age of " + str(37) #typecasting
# # print(message1)
#
# message1 = f"captain {var} plays at age of {age}"
# print(message1)

# var = ["dhoni","ashwin","rahul","hello"]
# a = var #shallow copy
# print(var)
# print(a)
#
# a = "zaheerkhan"
# print("after index change")
#
# print(var)
# print(a)

# var = " mohan "
# print(len(var))
#
# var = var.strip()
# print(len(var))


# var = " mohan is "
# print(len(var))
#
# var = var.strip()
# print(len(var))

# var = "!!!Dhoni won the match !!!!@@@@"
# print(len(var))
#
# var = var.strip(" !@")
# print(var)
# print(len(var))

# var = "!!!Dhoni won the match !!!!@@@@ &"
# print(len(var))
#
# var = var.lstrip("!@")
# print(var)
# print(len(var))

# var = {}
# for x in range(7):
#     var[x] = x*x
# print(var)

# var = {x:x*x for x in range(7)} #dict comprehension
# print(var)

# var = {x:x*x for x in range(7) if x%2 == 0} #dict comprehension
# print(var)

# var = {}
# for x in range(7):
#     if x%2 == 0:
#         var[x] = x*x
#     else:
#         var[x] = x+x
# print(var)

# var = {"name":"dhoni"}
# var1 = {"age":25}
# output = var + var1 #you can t concatenate two dict object
# print(output)

# var = {"name":"dhoni"}
# var1 = {"age":25}
# var1.update(var)
# print(var1)

# var = {"name":"dhoni"}
# var1 = {"age":25}
# output = {**var, **var1}
# print(output)
#
# # Usual method :
# var = {}
# for x in range(10):
#     if x%2 == 0:
#         a = var[x] = x*x
#         elif x%2 not= 1:
#         b = var[x] = x+x
#     else:
#         c = var[x] = x-x
#
# print(var)
# print(a)
# print(b)
# Comperhensive Method:

# var1 = {x:x*x for x in range(10)}
# print(var1)
#
# var2 = {x:x*x for x in range(10) if x%2 ==0}
# print(var2)

var3 = {x:x*x if x%2==0 else x+x for x in range(10) if x%2==1}
print(var3)

