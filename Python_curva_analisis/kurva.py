import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_csv("Data_CSV/NumberOfBagProduction.csv")

data['t'] = np.arange(1, len(data)+1)

plt.scatter(data['t'], data['Number of bags'])
plt.title("Data Produksi Tas EIGER")
plt.xlabel("Waktu (bulan)")
plt.ylabel("Produksi")
plt.show()