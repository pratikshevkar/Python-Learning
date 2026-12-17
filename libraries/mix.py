#combine programs of panda and matplotlib
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('sales.csv')

df["revenue"] = df["Quantity"]*df["Price"]
print(df)

# bar chart
# cat_rev = df.groupby("Category")["revenue"].sum()
# print(cat_rev)

# cat_rev.plot(
#     kind = "bar",
#     color = "green",
#     edgecolor = "black"
# )
# plt.title("category")
# plt.xlabel("category")
# plt.xticks(rotation=30)
# plt.show()

#pie
# cat_qty = df.groupby("Category")["Quantity"].sum()

# plt.pie(
#     cat_qty,
#     labels = cat_qty.index,
#     autopct = "%1.11f%%",
#     startangle=90
# )
# plt.title("cat wise quantity sold")
# plt.show()

#histo product price distri
# plt.hist(
#     df["Price"],
#     bins = 6,
#     color = "orange",
#     edgecolor = "green"
# )
# plt.title("product price distri")
# plt.xlabel("product price")
# plt.ylabel("no of prod")
# plt.show()

#scatter
# plt.scatter(
#     df["Quantity"],
#     df["revenue"],
#     color="green",
#     s=80
# )
# plt.title("Qty vs Rev")
# plt.xlabel("Quantity")
# plt.ylabel("Rev")
# plt.grid(True)
# plt.show()

#line plt
# plt.plot(
#     df["OrderID"],
#     df["revenue"],
#     color ="orange",
#     marker = "*"
# )
# plt.title("revenue across orders")
# plt.xlabel("orderid")
# plt.ylabel("revenue")
# plt.grid(False)
# plt.show()
