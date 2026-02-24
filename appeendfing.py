list = [1,2,4,5,7,15,17,26,33,34,38,42,48,52,58,61,67,83,85]
Found = False



#whatyoulookfor = int(input("what num do u wnana find ??"))

insertings = int(input("what num u wanna add ??"))

low = 0
high = len(list)-1
middle = (high + low)//2

while low <= high and Found == False:
    if insertings == list[middle]:
        print("I SEE IT its in the ",middle,"th place")
        Found = True
        break

    elif insertings < list[middle]:
        high = middle -1
        middle = (low + high)//2

    elif insertings > list[middle]:
        low = middle + 1
        middle = (low + high)//2
    
    else:
        print("itsnothere :( BUT IM gonna add it  ")
        #Found = False

if Found == False:
    list.insert(low,insertings)

print(list)
