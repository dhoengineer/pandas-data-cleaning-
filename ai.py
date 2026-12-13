import pandas as pd
import numpy as np
import re

df = pd.read_excel(r'C:\AI ENGINEER ROADMAP\AI ENGINEER CLASS\Pandas Cleaning Data\Customer Call List.xlsx')
print(df)
print()
#menghapus data duplikat
print(df.drop_duplicates())
print()
#menghapus kolom
df_hapus_kolom = df.drop(columns = 'Not_Useful_Column')
print(df_hapus_kolom)
print()
print(df['Last_Name'].str.strip())
print()
#using Lstrip 
df['Last_Name'] = df['Last_Name'].str.lstrip("..").str.lstrip("/").str.rstrip('_') #menghilangkan .. pada porter
print(df)
print()
#more simple way to remove unwanted characters
df['Last_Name'] = df['Last_Name'].str.strip("/,_")
print(df)
print()
#formating data values using regex
df["Phone_Number"] = df["Phone_Number"].str.replace("[^a-zA-Z0-9]", "", regex = True)
print(df)
print()
#mau formating 
df["Phone_Number"] = df["Phone_Number"].apply(lambda x : str(x))
df["Phone_Number"] = df["Phone_Number"].apply(lambda x : x[0:3] + "-" +x[3:6] + "-" + x[6:10])
print(df)
print()
#formating tahap dua untuk tulisan nan
df["Phone_Number"] = df["Phone_Number"].str.replace("nan--", "", regex = True)
df["Phone_Number"] = df["Phone_Number"].str.replace("--", "")
df["Phone_Number"] = df["Phone_Number"].str.replace("Na", "")
print(df)
print()
#df = df["Address"].str.split(",", n= 2 ,expand = True)
#print(df)
print()
df[['Street_Address', 'State', 'Zip_Code']] = df["Address"].str.split(",", n= 2 ,expand = True)
print(df)
print()

pd.set_option('display.max_columns', None)
#pd.set_option('display.width', 1000) # agar tabel tidak terpotong ke bawah

#formating Paying Custumer
df["Paying Customer"] = df["Paying Customer"].str.replace("Yes", "Y", regex = True)
print(df)
print()

df = df.replace("N/a", "", regex = True)
df =df.replace("NaN", "", regex = True) # gabisa karena NaN  bukan string, jadi ga bekerja pakai numpy
df = df.replace(np.nan, "")
print(df)

#menghapus baris yang gamau ditelfon custumer
for x in df.index:
    if df.loc[x, "Do_Not_Contact"] == "Yes":
        df.drop(x, inplace = True)

print(f"do not contact dihapus:{df}")
print()
for x in df.index:
    if df.loc[x,"Phone_Number"] == "":
        df.drop(x, inplace = True)

#another way to drop to drop null values
#df = df.dropna(subset = "Phone_Number"), inplace = True
print(f"phone number kosong dihapus:{df}")

#meriset index
df =df.reset_index(drop =True)
print(df)