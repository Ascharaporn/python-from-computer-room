import time
def my_money(pay,price):
    pays = pay - price

    if pay >= price:
        return (f"this is your money{pays}!!")
    elif price >= pay:
        return ("price more than pay")
try:
   pays= int(input("pls  pays fill in: "))
   prices= int(input("pls price fill in: "))
   payss = (my_money(pays,prices))
   print(payss)
   
except ValueError:
    print("pls refill")
time.sleep(1)