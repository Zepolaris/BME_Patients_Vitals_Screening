import pandas as pd
import matplotlib.pyplot as plt
#防中文
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
#1.用pandas做表格
data = {
    "患者编号": ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10"],
    "年龄段": ["儿童", "儿童", "儿童", "青年", "青年", "青年", "青年", "老年", "老年", "老年"],
    "体温": [37.5, 38.0, 39.8, 37.6, 40.0, 36.5, 36.7, 39.0, 36.5, 35.6]
}
df=pd.DataFrame(data)
print("表格")
print(df)
#用pandas算平均数：按年龄段分组，算出每个组的平均体温
#结果会变成一个新的表格
avg_temp=df.groupby("年龄段")["体温"].mean()#年龄段为index 体温为values
print("\n---分组计算后的平均体温---")
print(avg_temp)

#2.用Matplotlib画图
plt.figure(figsize=(12,8))
#重点！！！
#x轴：儿童，青年，老年这几个分类名
#y轴：平均体温
plt.bar(avg_temp.index,avg_temp.values,color=['blue','pink','green'],width=0.8,edgecolor='black')
plt.title("不同年龄段患者平均体温对比",fontsize=16)
plt.xlabel("年龄段",fontsize=12)
plt.ylabel("平均体温(℃)",fontsize=12)
plt.xticks(fontsize=12)
plt.yticks(fontsize=12)
#在柱子上直接显示具体的数值
for i,v in enumerate(avg_temp.values):#在柱子顶部写下数值，保留俩位小数
    plt.text(i,v+0.3,f"{v:.2f}",ha='center',fontsize=12,fontweight='bold')
plt.grid(axis='y',linestyle='--',alpha=0.3)#只横向加网格线
plt.show()




