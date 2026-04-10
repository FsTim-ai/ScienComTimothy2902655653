import pandas as pd
import matplotlib.pyplot as plt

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

def model_poly(val_x):
    return b0 + b1*val_x + b2*(val_x**2) + b3*(val_x**3)

def turunan_poly(val_x):
    return b1 + 2*b2*val_x + 3*b3*(val_x**2)

y_rata = sum(list_y) / n_data
y_prediksi = [model_poly(xi) for xi in list_x]

ss_res = sum((list_y[i] - y_prediksi[i])**2 for i in range(n_data))
ss_tot = sum((yi - y_rata)**2 for yi in list_y)

r_squared = 1 - (ss_res / ss_tot)
mae = sum(abs(list_y[i] - y_prediksi[i]) for i in range(n_data)) / n_data
rmse = (ss_res / n_data) ** 0.5

target_val = 25000
x_guess = float(n_data)

for _ in range(50):
    f_x = model_poly(x_guess) - target_val
    df_x = turunan_poly(x_guess)
    x_new = x_guess - (f_x / df_x) # Rumus Newton-Raphson
    
    if abs(x_new - x_guess) < 0.0001:
        break
    x_guess = x_new

nama_bulan = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", 
              "Juli", "Agustus", "September", "Oktober", "November", "Desember"]

def get_date_info(total_bulan):
    idx = int(total_bulan) - 1
    tahun = 2013 + (idx // 12)
    bulan = nama_bulan[idx % 12]
    return bulan, tahun

bln_jadi, thn_jadi = get_date_info(x_guess)
bln_mulai, thn_mulai = get_date_info(x_guess - 13)

print("=== POLINOMIAL DERAJAT 3 ===")
print(f"Persamaan: y = {b3:.3f}x³ + {b2:.3f}x² + {b1:.3f}x + {b0:.3f}")
print("-" * 45)
print(f"Koefisien Determinasi (R²): {r_squared:.4f}")
print(f"Mean Absolute Error (MAE) : {mae:.2f}")
print(f"Root Mean Square Error (RMSE): {rmse:.2f}")
print("-" * 45)
print(f"Gudang Kapasitas {target_val} tercapai: {bln_jadi} {thn_jadi}")
print(f"Waktu Mulai Pembangunan       : {bln_mulai} {thn_mulai}")

plt.figure(figsize=(10, 5))
plt.scatter(list_x, list_y, color='blue', label='Data Aktual', s=15)
line_x = [i * 0.1 for i in range(1, int(x_guess * 11))]
line_y = [model_poly(lx) for lx in line_x]
plt.plot(line_x, line_y, color='red', label='Garis Prediksi (Cubic)')
plt.axhline(y=target_val, color='green', linestyle='--', label='Batas 25.000')
plt.title("Proyeksi Produksi Tas dengan Model Polinomial")
plt.xlabel("Bulan (Sejak Januari 2013)")
plt.ylabel("Jumlah Produksi (Bags)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()