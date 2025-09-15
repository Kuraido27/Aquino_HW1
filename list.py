myList = [[],[]]
rows =int(input("Row: "))
column =int(input("Column: "))
nestedList = []

for x in range(rows):
    print(f"Row {x+1}")
    innerList=[]

    for y in range(column):
        score = float(input(f"\tEnter Score {y+1}: "))
        
        innerList.append(score)
    nestedList.append(innerList)

for x in range(len(nestedList)):
    for y in range(len(nestedList[x])):
        print(f"{nestedList[x][y]} ",end='')
    print() 

search = int(input("Enter Score to search:"))
for x in range(len(nestedList)):
    for y in range(len(nestedList[x])):
        if search == nestedList[x][y]:
            print(f"number {search} row: {x+1} column: {y+1}: found")
    