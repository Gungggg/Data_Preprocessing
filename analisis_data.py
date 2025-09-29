import pandas as pd
# import numpy as np

print("--- Memulai Proses ---")

print("\nLangkah 1: Mengintegrasikan Data...")
try:
    # Membaca semua file CSV dari folder yang sama
    customers_df = pd.read_csv('customers.csv')
    orders_df = pd.read_csv('orders.csv')
    products_df = pd.read_csv('products.csv')
    sales_df = pd.read_csv('sales.csv')
    print("Berhasil membaca semua file CSV.")

    # Mengganti nama kolom agar konsisten sebelum digabung
    products_df.rename(columns={'product_ID': 'product_id'}, inplace=True)
    
    # Proses penggabungan (merge) tabel
    merged_df = pd.merge(sales_df, orders_df, on='order_id')
    merged_df = pd.merge(merged_df, customers_df, on='customer_id')
    merged_df = pd.merge(merged_df, products_df, on='product_id')

    print("Integrasi data berhasil!")
    # Menyimpan hasil gabungan ke file CSV baru
    merged_df.to_csv('data_gabungan.csv', index=False)
    print("Data gabungan telah disimpan ke 'data_gabungan.csv'")

    # --- 2. Analisis Data ---
    print("\nLangkah 2: Menganalisis Data...")
    
    # Menghitung total pendapatan
    total_revenue = merged_df['total_price'].sum()
    print(f"Total Pendapatan Keseluruhan: ${total_revenue:,.2f}")

    # Mencari 5 produk terlaris
    # Menggunakan 'quantity_x' karena berasal dari sales.csv yang merepresentasikan kuantitas penjualan
    top_5_products = merged_df.groupby('product_name')['quantity_x'].sum().nlargest(5)
    print("\nTop 5 Produk Terlaris (berdasarkan kuantitas terjual):")
    print(top_5_products)

    # Mencari 5 negara bagian dengan penjualan tertinggi
    top_5_states = merged_df.groupby('state')['total_price'].sum().nlargest(5)
    print("\nTop 5 Negara Bagian dengan Penjualan Tertinggi:")
    print(top_5_states)

    # --- 3. Validasi Data ---
    print("\nLangkah 3: Memvalidasi Data...")

    # Memeriksa data yang kosong (missing values)
    missing_values = merged_df.isnull().sum().sum()
    print(f"\nTotal data yang kosong (missing values): {missing_values}")

    # Memeriksa data duplikat
    duplicate_rows = merged_df.duplicated().sum()
    print(f"Jumlah baris data yang terduplikasi: {duplicate_rows}")
    
    # Memeriksa konsistensi harga
    # Membuat kolom baru untuk perbandingan
    merged_df['calculated_price'] = merged_df['price_per_unit'] * merged_df['quantity_x']
    inconsistent_prices = merged_df[merged_df['total_price'] != merged_df['calculated_price']]
    print(f"Jumlah baris dengan total_price yang tidak konsisten: {len(inconsistent_prices)}")
    
    print("\n--- Proses Selesai ---")

except FileNotFoundError as e:
    print(f"\nERROR: File tidak ditemukan! Pastikan file '{e.filename}' ada di folder yang sama dengan script ini.")
except Exception as e:
    print(f"\nTerjadi error: {e}")