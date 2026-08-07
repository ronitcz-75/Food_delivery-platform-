import time as t

user=input("Hello sir welcome to our food delivery platform\n which type of food you what to order\n We have\n1)south indian\n2)non veg\n3)veg\nWhich type of food you want to oder sir: ")

# Menu list of food non veg

menu=("\n****Non veg list*****\n 1)₹100-Chicken\n2)₹200-Meat\n3)₹200-chicken paner\n4)₹250-potato roasted chicken\n")

#Menu of veg 

menu2=("\n*****veg list*****\n1)₹20 aloo paner\n2)₹15 panner roti\n3)₹20 paner nan\n4)₹15 samosa\n")

#Menu of south indian dishes

menu3=("\n*****south indian*******\n1)₹50-Dosa\n2)₹10-idli\n3)₹10-vada\n4)₹80-masala dosa\n\5)₹95-paner dosa\n")


#Non veg food class

class food_non_veg:
    Nonveg="Chicken"
    Nonve="Meat"
    non = "chicken paneer"
    non2 = "potato roast chicken"
    @staticmethod
    def info():
        print("Thanks for shoping visit again\n And have a good day!!!")
Non=food_non_veg()

#veg food 
       
class food_veg(food_non_veg):
    food1 = "aloo panner"
    food2 = "panner roti"
    food3 = "Panner nan"
    food4 = "samosa"
    @staticmethod
    def thanks():
        print("Thank you for odering visit again!!!")
veg=food_veg()

#south indian food 

class food_south(food_veg,food_non_veg):
    south1="Dosa"
    south2="idli"
    south3="vada"
    south4="masala dosa"
    south5="paner dosa"
    @staticmethod
    def again():
        print("Thank you oder again!!!!")
south=food_south()

#food oder list 
while True:
    if user=="non veg":
        print(menu)
    if user=="veg":
        print(menu2)
    if user=="south indian":
        print(menu3)
    elif user=="menu":
        print(menu,menu2,menu3)
    else:
        print("please enter in the option given")
    break

item=input("Enter which food you want to eat: ")

#items of non veg 
while True:
    if item=="chicken":
        print(Non.Nonveg,"Is order has been placed\nTime:-",t.ctime())
        print(Non.info())
    if item=="meat":
        print(Non.Nonve,"Is order has been placed\nTime:-",t.ctime())
        print(Non.info())
    if item=="chicken paner":
        print(Non.non,"Is order has been placed\nTime:-",t.ctime())
        print(Non.info())
    if item=="potato roast chicken":
        print(Non.non2,"Is order has been placed\nTime:-",t.ctime())
        print(Non.info())
    if item=="aloo paner":
        print(veg.food1,"s order has been placed\nTime:-",t.ctime())
        print(veg.thanks())
    if item=="paner roti":
        print(veg.food2,"s order has been placed\nTime:-",t.ctime())
        print(veg.thanks())
    if item=="paner nan":
        print(veg.food3,"s order has been placed\nTime:-",t.ctime())
        print(veg.thanks())
    if item=="samosa":
        print(veg.food4,"s order has been placed\nTime:-",t.ctime())
        print(veg.thanks())
    if item=="dosa":
        print(south.south1,"s order has been placed\nTime:-",t.ctime())
        print(south.again())
    if item=="idli":
        print(south.south2,"s order has been placed\nTime:-",t.ctime())
        print(south.again())
    if item=="vada":
        print(south.south3,"s order has been placed\nTime:-",t.ctime())
        print(south.again())
    if item=="masala dosa":
        print(south.south4,"s order has been placed\nTime:-",t.ctime())
        print(south.again())
    if item=="paner dosa":
        print(south.south5,"s order has been placed\nTime:-",t.ctime())
        print(south.again())
    else:
        print("please select item???")
    break

#review of customer 

review=int(input("how much you want to rate: "))
for i in range(3,6):
    if i<review>i:
        print("Thank you for your rating sir come again!!!")
    elif i> review<i:
        print("thank you for your feedback come agian!!!")
