# NYC_Taxi_Forecast

Short-term taxi demand forecasting in New York City using data mining techniques.

## Quick Start

1. Place `yellow_tripdata_2023-01.parquet` in `data/raw/`
2. Activate conda env: `conda activate pytorch`
3. Run all notebooks in order under `notebooks/`
4. Key results in `reports/figures/`

## Reproduce in One Command 

```bash
bash run.bat


## Reproduce on Windows
Run `run.bat` in Anaconda Prompt after placing the data file.


## environment
环境：anaconda激活的虚拟环境“pytorch”，python3.10
平台：vscode

## notebook

1. 
    数据加载与验证
    异常值初筛
    时间 & 空间分布探索
    输出一张基础趋势图到 reports/figures/
2.
    将原始行程数据 → 聚合为 每小时每个区域的 订单量
    构造时间特征（小时、星期几、是否周末等）
划分 时间有序的训练集/验证集/测试集（避免未来信息泄露）
    保存处理后的特征数据供建模使用
3. 要求	实现方式
    基线模型	    历史均值、线性回归、决策树
    扩展模型	    XGBoost（工业级强模型）
    误差分析	    全局指标 + 区域 MAE + 高峰/非高峰对比
    消融实验	    移除区域特征，验证其必要性
    关键洞察图	    1. XGBoost 特征重要性；2. 区域误差趋势图
    可复现性	    固定随机种子、保存预测结果

