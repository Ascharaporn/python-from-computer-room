num1 = float(input("ใส่ตัวเลขที่ 1: "))
operator = input("ใส่เครื่องหมาย (+, -, *, /): ")
num2 = float(input("ใส่ตัวเลขที่ 2: "))

result = 0
valid = True 


if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    
    if num2 == 0:
        print("Error: ห้ามหารด้วยศูนย์")
        valid = False
    else:
        result = num1 / num2
else:
    
    print("Error: เครื่องหมายไม่ถูกต้อง")
    valid = False


if valid == True:
    print("ผลลัพธ์คือ:", result)
