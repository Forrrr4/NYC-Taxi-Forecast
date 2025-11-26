@echo off
echo Running NYC Taxi Demand Forecasting Pipeline...

REM 激活 conda 环境（假设你用的是 Anaconda/Miniconda）
call conda activate pytorch

REM 依次执行 notebooks（使用 jupyter nbconvert --execute）
jupyter nbconvert --to notebook --execute notebooks/01_data_exploration.ipynb
jupyter nbconvert --to notebook --execute notebooks/02_feature_engineering.ipynb
jupyter nbconvert --to notebook --execute notebooks/03_modeling_and_evaluation.ipynb

echo.
echo Done. Check reports/figures/ for results.
pause