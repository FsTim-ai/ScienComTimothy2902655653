import pandas as pd

path_file = "Data_CSV/NumberOfBagProduction.csv"
df = pd.read_csv(path_file)

list_y = df.iloc[:, 1].tolist()  
list_x = [float(i + 1) for i in range(len(list_y))]
n_data = len(list_x)

sum_pangkat_x = [sum(xi**k for xi in list_x) for k in range(7)]
sum_kali_xy = [sum((list_x[i]**k) * list_y[i] for i in range(n_data)) for k in range(4)]

mat = [
    [sum_pangkat_x[0], sum_pangkat_x[1], sum_pangkat_x[2], sum_pangkat_x[3], sum_kali_xy[0]],
    [sum_pangkat_x[1], sum_pangkat_x[2], sum_pangkat_x[3], sum_pangkat_x[4], sum_kali_xy[1]],
    [sum_pangkat_x[2], sum_pangkat_x[3], sum_pangkat_x[4], sum_pangkat_x[5], sum_kali_xy[2]],
    [sum_pangkat_x[3], sum_pangkat_x[4], sum_pangkat_x[5], sum_pangkat_x[6], sum_kali_xy[3]]
]

orde = 4
for i in range(orde):
    diag_val = mat[i][i]
    for j in range(i, orde + 1):
        mat[i][j] /= diag_val

    for k in range(orde):
        if k != i:
            pengali = mat[k][i]
            for j in range(i, orde + 1):
                mat[k][j] -= pengali * mat[i][j]

b0, b1, b2, b3 = mat[0][4], mat[1][4], mat[2][4], mat[3][4]

print("=== POLINOMIAL DERAJAT 3 ===")
print(f"Persamaan: y = {b3:.3f}x³ + {b2:.3f}x² + {b1:.3f}x + {b0:.3f}")