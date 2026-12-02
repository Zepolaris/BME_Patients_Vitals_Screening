# BME Patients Vitals Screening

一个面向生物医学工程（Biomedical Engineering, BME）学习的 Python 数据处理与可视化项目。

本项目包含两个独立模块：

1. 使用 `Pandas` 读取患者生命体征数据，筛选体温或心率异常的患者。
2. 使用乳腺癌数据集进行诊断结果统计和特征相关性热力图分析。

## 项目结构

```text
.
├── patients.csv                         # 患者生命体征示例数据
├── yourself.py                          # 生命体征异常筛查
├── abnormal_report.csv                 # 运行 yourself.py 后生成
├── breast_cancer_wisconsin.csv         # 乳腺癌数据集
├── breast_cancer_demo.py               # 乳腺癌数据分析与可视化
├── Matplotlib.py                       # Matplotlib 基础绘图练习
├── pd_plt.py                           # Pandas 分组统计与绘图练习
├── Ma_scatter.png                      # 年龄与基因表达量散点图
├── Ma_bar.png                          # 不同人群身高对比柱状图
├── Ma_plot.png                         # 一周体温变化折线图
├── Breast_cancer.png                   # 乳腺癌良恶性分布图
├── Breast_cancer_heatmap_mean.png      # mean 特征相关性热力图
├── Breast_cancer_heatmap_se.png        # se 特征相关性热力图
└── Breast_cancer_heatmap_worst.png     # worst 特征相关性热力图
```

## 环境要求

- Python 3.9 或更高版本
- pandas
- matplotlib
- seaborn

安装依赖：

```bash
pip install pandas matplotlib seaborn
```

## 快速开始

### 1. 患者生命体征异常筛查

```bash
python yourself.py
```

程序会读取 `patients.csv`，并按照以下规则进行筛查：

- 体温 `temp >= 37.5`：标记为发热
- 心率 `heart_rate >= 100`：标记为心率过快

筛查结果会保存为 `abnormal_report.csv`。

`patients.csv` 的字段格式如下：

```csv
name,temp,heart_rate
Ado,36.5,80
Faye,38.0,90
Vera,36.0,120
```

### 2. 乳腺癌数据分析

```bash
python breast_cancer_demo.py
```

程序将：

- 读取 `breast_cancer_wisconsin.csv`
- 统计良性（`B`）和恶性（`M`）样本数量
- 绘制诊断结果分布图
- 分别绘制 `mean`、`se` 和 `worst` 特征的相关性热力图

生成的图像文件会保存在项目根目录下。

### 3. 基础数据可视化练习

```bash
python Matplotlib.py
python pd_plt.py
```

## 可视化结果

### 患者数据练习

![年龄与基因表达量散点图](Ma_scatter.png)

![不同人群身高对比柱状图](Ma_bar.png)

![患者一周体温变化折线图](Ma_plot.png)

### 乳腺癌数据分析

![乳腺癌良恶性分布](Breast_cancer.png)

![mean 特征相关性热力图](Breast_cancer_heatmap_mean.png)

![se 特征相关性热力图](Breast_cancer_heatmap_se.png)

![worst 特征相关性热力图](Breast_cancer_heatmap_worst.png)

## 项目说明

本项目主要用于学习 Python、Pandas、Matplotlib 和 Seaborn 在生物医学数据处理中的基本用法。项目中的阈值和示例数据仅用于编程练习，不构成医学诊断依据。

## 后续改进方向

- 增加命令行参数，允许用户自定义筛查阈值
- 对输入数据进行缺失值和异常格式校验
- 将分析结果导出为 Excel 或 HTML 报告
- 增加统计指标和模型评估
- 为核心函数补充单元测试

## License

本项目仅用于学习和研究，具体使用权限可根据需要补充许可证。
