# src/utils.py
import pandas as pd
import numpy as np
import os

def ensure_dir(directory):
    """确保目录存在，如果不存在则创建。"""
    os.makedirs(directory, exist_ok=True)

def load_raw_data(filepath):
    """
    加载原始数据，只读取必要列，并过滤无效区域ID。
    
    Args:
        filepath (str): 原始数据文件路径。
        
    Returns:
        pd.DataFrame: 清洗后的原始行程数据。
    """
    cols_needed = ['tpep_pickup_datetime', 'PULocationID']
    df = pd.read_parquet(filepath, columns=cols_needed)
    df['tpep_pickup_datetime'] = pd.to_datetime(df['tpep_pickup_datetime'])
    # 过滤无效区域（NYC Taxi Zones: 1–265）
    df = df[df['PULocationID'].between(1, 265)]
    return df

def aggregate_demand(df):
    """
    将原始行程数据聚合为小时级需求数据。
    
    Args:
        df (pd.DataFrame): 原始行程数据。
        
    Returns:
        pd.DataFrame: 聚合后的需求数据，包含 'pickup_hour' 和 'demand' 列。
    """
    df['pickup_hour'] = df['tpep_pickup_datetime'].dt.floor('H')
    demand_df = df.groupby(['pickup_hour', 'PULocationID']).size().reset_index(name='demand')
    return demand_df

def add_time_features(df):
    """
    为需求数据添加时间特征。
    
    Args:
        df (pd.DataFrame): 需求数据。
        
    Returns:
        pd.DataFrame: 添加了时间特征的需求数据。
    """
    df = df.copy()
    df['hour_of_day'] = df['pickup_hour'].dt.hour
    df['day_of_week'] = df['pickup_hour'].dt.dayofweek  # Mon=0, Sun=6
    df['is_weekend'] = (df['day_of_week'] >= 5).astype(int)
    df['date'] = df['pickup_hour'].dt.date
    return df

def split_by_time(df, train_end_date='2023-01-21', val_end_date='2023-01-26'):
    """
    按时间顺序严格划分训练集、验证集和测试集。
    
    Args:
        df (pd.DataFrame): 需求数据。
        train_end_date (str): 训练集结束日期。
        val_end_date (str): 验证集结束日期。
        
    Returns:
        tuple: (train_df, val_df, test_df)
    """
    train_end = pd.Timestamp(f'{train_end_date} 23:59:59')
    val_end = pd.Timestamp(f'{val_end_date} 23:59:59')

    train_df = df[df['pickup_hour'] <= train_end]
    val_df = df[(df['pickup_hour'] > train_end) & (df['pickup_hour'] <= val_end)]
    test_df = df[df['pickup_hour'] > val_end]

    return train_df, val_df, test_df