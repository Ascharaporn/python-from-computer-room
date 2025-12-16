def money(num):
    number = []
    for i in num:
     if i > 0:
        number.append("banana")
        return "you great"
     else:
        return "try again"
     
    return number
     
try:
 fruiit = [-1,-78,-5,-4]
 fruit_faverit = money(fruiit)
 print(f"it is fruit faverit{fruit_faverit}")
except ValueError:
 print("pls refill in")
