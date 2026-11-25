def find_positions(numbers,target):
    positions=[]

    for index,value in enumerate(numbers):
        if value==target:
            positions.append(index)

    return positions

numbers=[10,20,30,40,20]
target=20
result=find_positions(numbers,target)
print("Positions:",result)
