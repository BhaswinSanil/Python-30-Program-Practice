def add_Matrices(a,b):
    if len(a)!=len(b) or len(a[0])!=len(b[0]):
        raise ValueError("Matrices dimension are not matching")
    row,col=len(a),len(a[0])
    result=[[0]*col for _ in range(row)]
    for i in range(row):
        for j in range(col):
            result[i][j]=a[i][j]+b[i][j]
    return result
def matrix_transpose(a):
    return [[a[i][j] for i in range(len(a))] for j in range(len(a[0]))]

def mat_in():
    print("\n\nEnter matrix: ")
    row=int(input("Enter the number of rows: "))
    col=int(input("Enter the number of col: "))
    result=[]
    for i in range(row):
        result.append([])
        for j in range(col):
            print(f"Enter the ele at a[{i}][{j}]: ")
            result[i].append(int(input()))
    print(result)
    return result

print("Enter two matrix a and b so we can do matrix addition")
a=mat_in()
b=mat_in()

print("\n\nResult of Matrix addition: ")
print(add_Matrices(a,b))
print("\n\nTranspose of Matrix a: ")
print(matrix_transpose(a))
