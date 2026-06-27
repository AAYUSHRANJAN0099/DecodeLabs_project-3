import pandas as pd
import sqlite3

df = pd.read_excel("Dataset for Data Analytics.xlsx")

conn = sqlite3.connect("project3.db")

df.to_sql("orders", conn, if_exists="replace", index=False )

print("Import successful")

conn.close()


# TO RUN THIS QUERIES AND SHOW THE OUTPUT
# SELECT ALL THE CODE First Which is in the queries.sql file, Then PRESS Ctrl + Shift + Q , Then press Enter