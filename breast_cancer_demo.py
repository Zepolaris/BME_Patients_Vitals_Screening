import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
#1.读取数据
df = pd.read_csv("breast_cancer_wisconsin.csv")
#2.看看数据长啥样，有没有缺失值
print("---基本信息---")
print(df.info())
#计数，看恶行性和良性有多少人
counts = df['diagnosis'].value_counts()
print(counts)
#3.画图
plt.figure(figsize=(8, 6))
#统计diagnosis列里M（恶性），B（良性）的数量
bars = plt.bar(counts.index, counts.values, color=['blue', 'red'], edgecolor='black')
for i, v in enumerate(counts.values):  #i是柱子的位置（0和1），v是具体的数值
    plt.text(i, v + 10, str(v), ha='center', va='center', size=12)
plt.title("乳腺癌患者良恶性分布情况", size=14)
plt.xlabel("诊断结果(B:良性,M:恶性)", size=12)
plt.ylabel("人数", size=12)
plt.grid(True, linestyle="--", alpha=0.5)
#为了不要贴顶，把Y轴拉高一点
plt.ylim(0, max(counts.values) * 1.1)
plt.tight_layout()
plt.savefig("Breast_cancer.png", dpi=300)
#热力图
#1.提取纯数字的列（去掉id和diagnosis这种文字列）
numeric_df = df.select_dtypes(include=['float64', 'int64'])
#2.只取前mean列特征
selected_features = numeric_df.iloc[:, 1:11]
#画布（热力图要大一些）
plt.figure(figsize=(10, 10))
#4.使用seaborn画热力图
sns.heatmap(selected_features.corr(),
            annot=True,       #把具体的相关系数写道格子里
            cmap='coolwarm',  #红蓝配色（越红越正相关，越蓝越负相关)
            fmt=".2f",        #保留俩位小数
            linewidths=.5)    #格子之间加俩条细线，显得高级
plt.title("乳腺癌相关性热力图(mean特征)", size=16)
plt.tight_layout()  #先调间距，再保存，避免坐标标签被裁掉
plt.savefig("Breast_cancer_heatmap_mean.png", dpi=300)

numeric_df = df.select_dtypes(include=['float64', 'int64'])
#2.只取se列特征：se 是第 12–21 列（iloc 从 11 到 20），原来写成 12:21 会漏掉 radius_se
selected_features = numeric_df.iloc[:, 11:21]
#画布（热力图要大一些）
plt.figure(figsize=(10, 10))
#4.使用seaborn画热力图
sns.heatmap(selected_features.corr(),
            annot=True,       #把具体的相关系数写道格子里
            cmap='coolwarm',  #红蓝配色（越红越正相关，越蓝越负相关)
            fmt=".2f",        #保留俩位小数
            linewidths=.5)    #格子之间加俩条细线，显得高级
plt.title("乳腺癌相关性热力图(se特征)", size=16)
plt.tight_layout()
plt.savefig("Breast_cancer_heatmap_se.png", dpi=300)

numeric_df = df.select_dtypes(include=['float64', 'int64'])
#2.只取worst列特征：worst 是第 22–31 列（iloc 从 21 到 30），原来写成 22:34 会漏掉 radius_worst
selected_features = numeric_df.iloc[:, 21:31]
#画布（热力图要大一些）
plt.figure(figsize=(10, 10))
#4.使用seaborn画热力图
sns.heatmap(selected_features.corr(),
            annot=True,       #把具体的相关系数写道格子里
            cmap='coolwarm',  #红蓝配色（越红越正相关，越蓝越负相关)
            fmt=".2f",        #保留俩位小数
            linewidths=.5)    #格子之间加俩条细线，显得高级
plt.title("乳腺癌相关性热力图(worst特征)", size=16)
plt.tight_layout()
plt.savefig("Breast_cancer_heatmap_worst.png", dpi=300)
plt.show()
