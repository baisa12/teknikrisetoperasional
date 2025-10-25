import pulp

# -------------------------------
# MODEL TRANSPORTASI (TRO)
# -------------------------------

# Data
gudang = ["G1", "G2", "G3"]
toko = ["T1", "T2", "T3", "T4", "T5"]

biaya = [
    [4, 6, 9, 5, 8],   # G1 -> T1..T5
    [5, 4, 7, 6, 6],   # G2 -> T1..T5
    [8, 7, 6, 4, 5]    # G3 -> T1..T5
]

kapasitas = {"G1": 100, "G2": 150, "G3": 120}
permintaan = {"T1": 80, "T2": 70, "T3": 90, "T4": 60, "T5": 70}

# Model
model = pulp.LpProblem("Optimasi_Transportasi", pulp.LpMinimize)
x = pulp.LpVariable.dicts("x", (gudang, toko), lowBound=0, cat='Continuous')

# Fungsi tujuan
model += pulp.lpSum(biaya[i][j] * x[gudang[i]][toko[j]] for i in range(len(gudang)) for j in range(len(toko)))

# Kendala kapasitas
for g in gudang:
    model += pulp.lpSum(x[g][t] for t in toko) <= kapasitas[g], f"Supply_{g}"

# Kendala permintaan
for t in toko:
    model += pulp.lpSum(x[g][t] for g in gudang) == permintaan[t], f"Demand_{t}"

# Solve
solver = pulp.PULP_CBC_CMD(msg=False)
model.solve(solver)

# -------------------------------
# OUTPUT YANG DIPERINDAH
# -------------------------------
print("="*60)
print("💼 HASIL OPTIMASI MODEL TRANSPORTASI".center(60))
print("="*60)
print(f"Status Optimasi   : {pulp.LpStatus[model.status]}")
print(f"Total Biaya Minimum: Rp {pulp.value(model.objective):,.0f}")
print("-"*60)
print("Distribusi Optimal (Unit Barang):\n")

# Header tabel
header = f"{'Gudang':<10} | " + " | ".join([f"{t:<6}" for t in toko])
print(header)
print("-"*60)

# Isi tabel
for g in gudang:
    row = f"{g:<10} | " + " | ".join([f"{x[g][t].varValue:6.0f}" for t in toko])
    print(row)

print("-"*60)
print("Keterangan:")
print("💡 Nilai menunjukkan jumlah unit dikirim dari Gudang ke Toko.")
print("📉 Tujuan model: meminimalkan total biaya transportasi.")
print("="*60)
