matrix1 = [
    [10,20,33],
    [9,2,3]
    ]

matrix2 = [
    [10,42,30],
    [5,2,3]
    ]

sum = [[0,0,0],[0,0,0]]


for i in range(len(matrix1)):
    for j in range(len(matrix1[i])):
        sum[i][j] = matrix1[i][j]+ matrix2[i][j]

for i in range(len(sum)):
    for j in range(len(sum[i])):        
        print(f"sum[{i}][{j}] = {sum[i][j]}", end = " ")
    print()