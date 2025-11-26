
---

### 2. `DATASET.md`（数据集说明）

```markdown
# Dataset Documentation

## Source
- NYC TLC Trip Record Data: https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page
- File used: `yellow_tripdata_2023-01.parquet` (January 2023)

## License
Public domain (NYC Open Data). No restrictions.

## Features Used
- `tpep_pickup_datetime`: Pickup timestamp
- `PULocationID`: Pickup Taxi Zone ID (used as spatial unit)
- Optional (future): Weather from NOAA, holidays

## Preprocessing Steps
1. Filter valid pickups (non-null datetime & location)
2. Remove trips with negative fare/distance
3. Aggregate demand by `(PULocationID, 60-minute time window)`
4. Split by time: Train (first 21 days), Val (next 5), Test (last 5)

## Data Splits
- Temporal split to avoid leakage
- No random shuffling