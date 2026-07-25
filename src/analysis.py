import pandas as pd
import matplotlib.pyplot as plt
import os

output_dir = "output"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

df = pd.read_csv("data/sales.csv")
print("Данные загружены!")
print(df.head())

print("\nИнформация о данных:")
print(df.info())

print("\nПропуски в данных:")
print(df.isnull().sum())

total_sales = df["Sales"].sum()
print(f"\nОбщая выручка: {total_sales}")

region_sales = df.groupby("Region")["Sales"].sum()
print("\nВыручка по регионам:")
print(region_sales)

product_sales = df.groupby("Product")["Sales"].sum()
print("\nВыручка по продуктам:")
print(product_sales)

region_avg = df.groupby("Region")["Sales"].mean()
print("\nСредний чек по регионам:")
print(region_avg)

plt.figure(figsize=(8, 5))
region_sales.plot(kind="bar", color="skyblue")
plt.title("Выручка по регионам", fontsize=14)
plt.xlabel("Регион")
plt.ylabel("Выручка")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(f"{output_dir}/sales_by_region.png")
print(f"\nГрафик сохранён: {output_dir}/sales_by_region.png")

plt.figure(figsize=(7, 7))
product_sales.plot(kind="pie", autopct="%1.1f%%", startangle=90)
plt.title("Доля продуктов в выручке", fontsize=14)
plt.ylabel("")
plt.tight_layout()
plt.savefig(f"{output_dir}/sales_by_product.png")
print(f"График сохранён: {output_dir}/sales_by_product.png")

df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.to_period("M")
monthly_sales = df.groupby("Month")["Sales"].sum()

plt.figure(figsize=(8, 5))
monthly_sales.plot(kind="line", marker="o", color="green")
plt.title("Динамика продаж по месяцам", fontsize=14)
plt.xlabel("Месяц")
plt.ylabel("Выручка")
plt.grid(True)
plt.tight_layout()
plt.savefig(f"{output_dir}/sales_by_month.png")
print(f"График сохранён: {output_dir}/sales_by_month.png")

print("\nАнализ завершён! Все графики сохранены в папке output/")
