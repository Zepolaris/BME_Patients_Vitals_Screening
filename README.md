# BME Patients Vitals Screening

面向生物医学工程（Biomedical Engineering, BME）学习的 Python 数据分析项目集：
从患者生命体征筛查，到基础可视化、乳腺癌诊断数据、中风风险数据的统计与可视化。

> 纯学习用途，数据与阈值不构成任何医学诊断依据。

## 项目模块

| # | 模块 | 内容 | 入口 |
|---|---|---|---|
| 1 | 生命体征异常筛查 | 按体温 / 心率阈值筛选异常患者，导出报告 | `yourself.py` |
| 2 | 基础数据可视化 | Pandas 分组统计、Matplotlib 散点 / 柱状 / 折线图 | `Matplotlib.py`、`pd_plt.py` |
| 3 | 乳腺癌数据分析 | WDBC 数据集良恶性统计 + 三类特征相关性热力图 | `breast_cancer_demo.py` |
| 4 | 中风风险数据分析 | 5110 例中风数据集的患病比例、吸烟状况分布可视化 | `healthcare_dataset_stroke.py` |

## 项目结构

```text
.
├── patients.csv                          # 患者生命体征示例数据
├── yourself.py                           # 生命体征异常筛查
├── abnormal_report.csv                   # 运行 yourself.py 后生成
│
├── Matplotlib.py                         # Matplotlib 基础绘图练习
├── pd_plt.py                             # Pandas 分组统计与绘图练习
├── Ma_scatter.png                        # 年龄与基因表达量散点图
├── Ma_bar.png                            # 不同人群身高对比柱状图
├── Ma_plot.png                           # 一周体温变化折线图
│
├── breast_cancer_wisconsin.csv           # 乳腺癌数据集（WDBC，569 例）
├── breast_cancer_demo.py                 # 乳腺癌统计与相关性热力图
├── Breast_cancer.png                     # 良恶性分布图
├── Breast_cancer_heatmap_mean.png        # mean 特征相关性热力图
├── Breast_cancer_heatmap_se.png          # se 特征相关性热力图
├── Breast_cancer_heatmap_worst.png       # worst 特征相关性热力图
│
├── healthcare-dataset-stroke-data.csv    # 中风数据集（5110 例）
├── healthcare_dataset_stroke.py          # 中风数据统计与可视化
├── healthcare_dataset_stroke_bar.png     # 中风 / 未中风人数柱状图
├── healthcare_dataset_stroke_pie.png     # 中风比例饼图
└── healthcare_dataset_stroking_pie.png   # 吸烟状况饼图
```

## 环境要求

- Python 3.9 或更高版本
- pandas
- matplotlib
- seaborn

```bash
pip install pandas matplotlib seaborn
```

## 快速开始

### 1. 患者生命体征异常筛查

```bash
python yourself.py
```

读取 `patients.csv`，按以下规则筛查并输出 `abnormal_report.csv`：

- 体温 `temp >= 37.5`：标记为发热
- 心率 `heart_rate >= 100`：标记为心率过快

`patients.csv` 字段格式：

```csv
name,temp,heart_rate
Ado,36.5,80
Faye,38.0,90
Vera,36.0,120
```

### 2. 基础数据可视化练习

```bash
python Matplotlib.py
python pd_plt.py
```

- `Matplotlib.py`：散点图、柱状图、折线图三张基础图，输出 `Ma_scatter.png`、`Ma_bar.png`、`Ma_plot.png`
- `pd_plt.py`：按年龄段 `groupby` 求平均体温后画柱状图，并直接在柱顶标注数值

### 3. 乳腺癌数据分析

```bash
python breast_cancer_demo.py
```

程序将：

- 读取 `breast_cancer_wisconsin.csv`（569 例，30 个数值特征）
- 统计良性（`B`）与恶性（`M`）样本数量
- 绘制诊断结果分布图
- 分别绘制 `mean`、`se`、`worst` 三组特征的相关性热力图

### 4. 中风风险数据分析

```bash
python healthcare_dataset_stroke.py
```

程序将读取 `healthcare-dataset-stroke-data.csv`（5110 例、12 列），并输出：

- `healthcare_dataset_stroke_bar.png`：中风 / 未中风人数柱状图
- `healthcare_dataset_stroke_pie.png`：中风比例饼图
- `healthcare_dataset_stroking_pie.png`：吸烟状况饼图

数据集字段：

| 字段 | 含义 |
|---|---|
| `id` | 样本编号 |
| `gender` | 性别 |
| `age` | 年龄 |
| `hypertension` | 是否有高血压（0/1） |
| `heart_disease` | 是否有心脏病（0/1） |
| `ever_married` | 是否已婚 |
| `work_type` | 工作类型 |
| `Residence_type` | 居住地类型（Urban / Rural） |
| `avg_glucose_level` | 平均血糖水平 |
| `bmi` | 体质指数 |
| `smoking_status` | 吸烟状况 |
| `stroke` | 是否中风（1 = 是，0 = 否） |

数据概况：

- 共 **5110** 例，其中中风 **249** 例（**4.9%**），未中风 4861 例（95.1%）
- **类别高度不平衡**：后续建模不能只看准确率，应关注召回率、F1、ROC-AUC
- `bmi` 有 201 条缺失值（`N/A`），建模前需填补或剔除
- 年龄范围 0.1–82 岁，均值约 43 岁
- 吸烟状况：从未吸烟 1892、未知 1544、曾经吸烟 885、现在吸烟 789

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

### 中风数据分析

![中风人数统计](healthcare_dataset_stroke_bar.png)

![中风比例](healthcare_dataset_stroke_pie.png)

![吸烟状况分布](healthcare_dataset_stroking_pie.png)

## 数据来源

- **乳腺癌（WDBC）**：UCI Machine Learning Repository 的
  [Breast Cancer Wisconsin (Diagnostic)](https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic)
  数据集，569 例；与 `sklearn.datasets.load_breast_cancer()` 为同一份数据。
- **中风数据**：Kaggle
  [Stroke Prediction Dataset](https://www.kaggle.com/datasets/fedesoriano/stroke-prediction-dataset)，
  5110 例。数据为公开脱敏数据，仅用于学习与演示。

## 项目说明

本项目主要用于学习 Python、Pandas、Matplotlib 和 Seaborn 在生物医学数据处理中的基本用法。
所有阈值、统计结果与图表均为编程练习，**不能用于临床诊断或健康建议**。

## 后续改进方向

- 生命体征筛查：增加命令行参数，允许自定义阈值；增加缺失值与格式校验
- 乳腺癌分析：补充特征选择与分类模型（逻辑回归 / 随机森林）及交叉验证
- 中风分析：处理类别不平衡（过采样 / 加权），训练风险预测模型并报告 ROC-AUC
- 通用：把重复的绘图代码抽成工具函数；为关键逻辑补充单元测试；结果导出为 Excel / HTML 报告

## License

本项目仅用于学习和研究，具体使用权限可根据需要补充许可证。
