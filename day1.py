import pandas as p
# data=p.Series(10)
# data1=p.Series([1,2,3,4])
# print(data1)


# data1=p.read_csv("./student.csv")
# print(data1)

# data2=p.read_json("./student.json")
# print(data2)


data3=p.read_excel("C:\Users\chand\OneDrive\days--(- . -)\Day2\DairyMilk_Sales_AndhraPradesh_2022.xlsx",engine='openpyxl')
# data3=p.read_excel("./aa.xlsx")
print(data3)