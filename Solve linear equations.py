import numpy as np

from fractions import Fraction as f



#Definitions of functions

def multiply_rows(mat, row, num):
    mat_new = mat.copy()
    mat_new[row] = mat_new[row]*num
    return mat_new

def add_rows(mat, row1, row2, num):
    mat_copy = mat.copy()
    mat_copy[row2] = mat_copy[row1]*num + mat_copy[row2]
    return mat_copy

def swap_rows(mat, row1, row2):
    mat_copy = mat.copy()
    mat_copy[row1], mat_copy[row2] = mat_copy[row2],mat_copy[row1]
    return mat_copy



#Input
nrow = int(input("Total number of rows:"))
inp_matA = []
for row in range(0, nrow):
    row_temp = []
    for col in range(0, nrow):
        ele = int(input(f"the the ele {col+1} of row {row+1}:"))
        row_temp.append(ele)
    inp_matA.append(row_temp)


inp_matb = []
for row in range(0, nrow):
    row_temp = []
    ele = int(input(f"row {row+1} of b:"))
    row_temp.append(ele)
    inp_matb.append(row_temp)
    del row_temp


for x in range(0,nrow):
    inp_matA[x].extend(inp_matb[x])

A = np.array(inp_matA)



#convert to fraction

def mat_frac(mat):
    nrow, ncol = mat.shape
    mat_copy = mat
    mat_req = []
    for row in range(0,nrow):
        a_row = []
        for col in range(0,ncol):
            a = f(mat_copy[row, col])
            a_row.append(a)
        mat_req.append(a_row)
    return np.array(mat_req)

A = mat_frac(A)
print("\n", A)



#put rows with 0 to bottom

def zero_bottom(mat, column):
    nrow, ncol = mat.shape
    mat_copy = mat.copy()
    for x in range(0,nrow):
        if mat_copy[x, column] == 0:
            for y in range(nrow-1, -1, -1):
                if mat_copy[y, column] != 0:
                    mat_copy[[x, y]] = mat[[y, x]]
                    break
                    
            break

    #checking
    for x in range(0,nrow):
        if mat_copy[x, column] == 0:
            for y in range(x+1, nrow):
                if mat_copy[y, column] != 0:
                    return zero_bottom(mat_copy, column)
            break
    return(mat_copy)

# A = zero_bottom(A, 0)
print("\n", A)

# print("\n", zero_bottom(A,0))



def ref(mat):
    mat_copy = mat.copy()
    nrow, ncol = mat.shape
    ncol -= 1
    for col in range(0, ncol ):
        mat_copy = zero_bottom(mat_copy, col)
        for row in range(col, nrow):
            if mat_copy[row, col] != 0:
                mat_copy = multiply_rows(mat_copy, row, f(1,(mat_copy[row,col])))
                non0row = row
        for t in range(col+1, non0row + 1):
            mat_copy = add_rows(mat_copy, col, t, f(-1))
 #       break
    return(mat_copy)

A = ref(A)
print("\n", A)



# converting ref matrix to rcf matrix

def rcf(mat):
    nrow, ncol = mat.shape
    ncol -= 1
    mat_copy = mat.copy()
    for row in range(nrow-1, 0, -1):
        for col in range(0, ncol):
            if mat_copy[row,col] != 0:
                for t in range(0, row):
                    mat_copy = add_rows(mat_copy, row, t, f(-mat[t, col]))
    return mat_copy

A = rcf(A)
print("\n", A)

x, lcol = A.shape
lcol -= 1
soln = A[:,lcol]
print("\n", soln)