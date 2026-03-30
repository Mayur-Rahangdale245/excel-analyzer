import pandas as pd

def load_file():
    while True:
        file_name = input("Enter file name: ")

        try:
            df = pd.read_excel(file_name)
            print("File loaded successfully!")
            return df

        except:
            print("File not found, try again.")

df = load_file()

print("\n--- Preview ---")
print(df.head())


df = df.dropna(how="all")
df["Sales"] = df["Sales"].fillna(0)

print("\n--- Cleaned Data ---")
print(df)


total_sales = df["Sales"].sum()
avg_sales = df["Sales"].mean()

print("\n--- Summary ---")
print("Total sales:", total_sales)
print("Average sales:", avg_sales)
print("Number of Records:", len(df))


df["Total"] = total_sales


output_file = input("Enter output file name: ")

if not output_file.endswith(".xlsx"):
    output_file += ".xlsx"

df.to_excel(output_file, index=False)

print(f"\nFile saved successfully as {output_file}")