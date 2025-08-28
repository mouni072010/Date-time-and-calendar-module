import random

import time

def getRandomDate(startDate,endDate):
    print("Printing random date between",startDate,"and",endDate)
    randomGen=random.random()
    dateFormat ='%m/%d/%Y'
    
    starttime=time.mktime(time.strptime(startDate,dateFormat))
    
    endtime=time.mktime(time.strptime(endDate,dateFormat))
    
    
    randomTime =starttime +randomGen *(endtime - starttime)
    
    randomDate =time.strftime(dateFormat,time.localtime(randomTime))
    
    return randomDate


print("Random Date =",getRandomDate("10/13/2015","10/05/2025"))