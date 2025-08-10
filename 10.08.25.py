# def big(a,b):
#     if a > b:
#       return a

#     else :
#        return b

# max = big (5,3)
# print(max)






# c=int(input('enter your first number'))
# d=int(input('enter your second number'))

# def maximum(c,d):
#     if c>d : 
#       return c


#     else :
#         return d 


# result = maximum(c,d)
# print(result)



# e=int(input('enter your first number'))
# f=int(input('enter your second number'))
# g=int(input('enter your third number'))

# def maximum(c,d):
#     if e>f : 
#       if e>g :
#           return e 
#       else :
#           return g    


#     else:
#         if f>g :
#            return f
#         else :
#             return g    
        


# result = maximum(c,d)
# print(result)




name = "python"
 

# def reverse():
#         print(name[::-1])

# reverse()



name = "python"

reversed_name = ""

i = len(name) - 1  # start from last index

while i >= 0:
    reversed_name += name[i]
    i -= 1
print(reversed_name)


name = "python"
reversed_name = ""

for char in name:
    reversed_name = char + reversed_name  # put each char at the front
print(reversed_name)
