def hotelcost(nights):
    return 140*nights


def planeridecost(city):
    if "LA" == city:
        return 175
    elif "LV" == city:
        return 230
    elif "New York" == city:
        return 240
    elif "Tampa" == city:
        return 230
    
    
def rentalcarcost(days):
    if days>=7 :
        return 40*days -50
    elif days>=3 :
        return 40*days - 30
    
    else:
        return 40*days
    
def tripcost(city,days,spending_money):
    return rentalcarcost(days) + hotelcost(days)+planeridecost(city)+ spending_money


print("Cost of rental car: ",rentalcarcost(6))
print("Cost of plane ride: ",planeridecost("LA"))
print("Cost of Hotel room: ",hotelcost(7))

print(" total Cost of the trip: ",tripcost("LA",7,500))
print("Tampa",6,500)

    
        