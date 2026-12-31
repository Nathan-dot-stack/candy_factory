# recieve perlins order
amount = int(input(" ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n please enter the amount of perlins you would like to order: ") )

if amount <1:
    exit("erorr: the amount must be bigger than 0")
if amount >10000:
    exit("erorr: the amount is to big: please contact costumer service")    

club = input("\ndo you have club membership? y/n: ")
express = input("do you want an express delivery? y/n: ")
print(" ")


huge_pack = amount // 48
mid_pack = amount % 48 // 12
small_pack = amount % 48 % 12 //4
ind_pack = amount % 48 % 12 % 4


weight = huge_pack * 800 + mid_pack * 220 + small_pack * 80 + ind_pack * 18
weight_kg = weight // 1000
weight_g = weight % 1000


if weight < 5000:
    vehicle = "elec_bike"
elif 5000 < weight <20000:
    vehicle = "motor_bike"    
else:
    vehicle = "van"


#price_1
price_1 = huge_pack * 120 + mid_pack * 35 + small_pack * 14 + ind_pack * 4


#price_2
if huge_pack > 3:
    price_2 = price_1 * 0.9
else:
    price_2 = price_1


#price_3
if club == "y" and price_2 >= 200:
    price_3 = price_2 - 15
else:
    price_3 = price_2


if express == "n":
    del_cost = 25
    if price_3 >= 300:
        del_cost = 0
elif express == "y":
    if vehicle == "van":
        del_cost = 90 
    else:
        del_cost = 50

total_price = price_3 + del_cost


if ind_pack > 0:
    warning = "warning: Individual pralines sent via express delivery may melt or break! "


if huge_pack > 0:
    print(f"huge packs: {huge_pack}")
if mid_pack > 0:
    print(f"mid packs: {mid_pack}")    
if small_pack > 0:
    print(f"small packs: {small_pack}")    
if ind_pack > 0:
    print(f"individual perlins: {ind_pack}")    

print(f"\ndelivery details: \nweight: {weight_kg} kg, {weight_g} g \nvehicle: {vehicle} ")
if express == "y":
    print("express delivery")

print(f"\nprice: {price_1} ils \n")

if huge_pack > 3:
    print(f"big order discount: {price_1 - price_2} ils")

if club == "y" and price_2 >= 200:
    print(f"club membershup discount: 15 ils")

print(f"delivery cost: {del_cost} ils \n")
print(f"total price: {total_price} ils \n")

if ind_pack > 0:
    print(warning)

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")    