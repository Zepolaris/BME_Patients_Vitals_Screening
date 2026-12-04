import pandas as pd
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
#1.读取数据
df = pd.read_csv("healthcare-dataset-stroke-data.csv")
#2.看看数据长啥样，有没有缺失值
print("---基本信息---")
print(df.info())
#计数，看中风和没中风各有多少人；sort_index 保证 0 在前、1 在后，颜色顺序才固定
counts = df['stroke'].value_counts().sort_index()
print(counts)
#柱状图
plt.figure(figsize=(8, 6))
bars = plt.bar(counts.index, counts.values, color=['blue', 'red'], edgecolor='black')
#把 0/1 换成中文刻度，x 轴就不会出现 -0.25、0.25 这种刻度
plt.xticks(counts.index, ['未中风', '中风'])
for i, v in enumerate(counts.values):  #i是柱子的位置（0和1），v是具体的数值
    plt.text(i, v + counts.max() * 0.02, str(v), ha='center', va='center', size=12)
plt.title("是否中过风人数统计总量", size=14)
plt.xlabel("诊断结果", size=12)
plt.ylabel("人数", size=12)
plt.ylim(0, counts.max() * 1.1)  #给顶部数字留空间
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()  #先调间距，再保存，避免文字被裁掉
plt.savefig("healthcare_dataset_stroke_bar.png", dpi=300)
#饼图
plt.figure(figsize=(8, 6))
plt.pie(counts, labels=['未中风', '中风'], autopct='%.1f%%', startangle=90)
#autopct='%.1f%%'自动显示百分比，保留一位小数。startangle=90从正上方开始画，舒服。
plt.title("中风分布")
plt.tight_layout()
plt.savefig("healthcare_dataset_stroke_pie.png", dpi=300)
#饼图：吸烟情况
#统计吸烟情况
counts_smoking = df['smoking_status'].value_counts()
plt.figure(figsize=(8, 6))
#直接用 value_counts 的 index 当标签，顺序天然一致；
#原来手写的 labels 顺序是 formerly/never/smokes/Unknown，和统计结果的顺序对不上，会把扇区标错。
plt.pie(counts_smoking, labels=counts_smoking.index, autopct='%.1f%%', startangle=90)
plt.title("吸烟统计图")
plt.tight_layout()
plt.savefig("healthcare_dataset_stroking_pie.png", dpi=300)
plt.show()
