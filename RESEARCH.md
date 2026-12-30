
# Forecasting Research

## 1. Objective

The objective of this experiment is to compare different forecasting methods to predict daily food-item demand for the canteen.

The experiment uses Mean Absolute Error (MAE) to measure forecasting accuracy. A lower MAE indicates better predictions.

## 2. Dataset

The experiment uses the generated canteen dataset.

- Total cleaned orders: 5,082
- Menu items: 16
- Items appearing in cleaned orders: 14
- Dataset period: 9 July 2026 to 16 September 2026
- Total calendar days: 70

The last seven days were held back for testing.

| Dataset | Date range | Days |
|---|---|---:|
| Training | 9 July – 9 September 2026 | 63 |
| Testing | 10 September – 16 September 2026 | 7 |

The training data was used to build forecasts, while the actual sales during the testing period were used to evaluate them.

## 3. Forecasting Methods

### Method 1: Same-Weekday Average

For each item, the average quantity sold on the same weekday was calculated using the training data.

For example, to predict Monday sales, the method calculates the average of the previous Mondays in the training period.

Days without sales are included as zero.

The average is rounded to a whole number to produce the final forecast.

### Method 2: Overall Daily Average

For each item, the total quantity sold during the 63 training days was divided by 63.

This average daily quantity was used as the prediction for every day in the testing period.

This method does not consider weekday-specific demand patterns.

### Baseline: Previous Week's Same Day

The baseline predicts each item's sales by using its actual sales from exactly seven days earlier.

For example, sales on 10 September are predicted using sales on 3 September.

## 4. Evaluation Metric

Mean Absolute Error (MAE) was used to compare the methods.

MAE is calculated as:

MAE = Sum of absolute differences between predicted and actual quantities / Number of comparisons

The evaluation includes all 14 items across the seven testing days, giving 98 item-day comparisons.

A lower MAE means the forecast is closer to actual sales.

## 5. Results

The experiment produced the following results:

| Forecasting Method | MAE |
|---|---:|
| Baseline: Previous Week's Same Day | 4.551 |
| Method 1: Same-Weekday Average | 3.663 |
| Method 2: Overall Daily Average | 5.082 |

### Analysis

Method 1 achieved the lowest MAE of 3.663 and performed better than the other two methods.

It reduced the MAE by approximately 19.5% compared with the baseline.

Method 2 achieved the highest MAE of 5.082. This suggests that using one overall daily average does not capture differences in demand between weekdays.

The results indicate that weekday-based sales patterns are useful for forecasting canteen demand.

## 6. Conclusion

Based on this experiment, the same-weekday average method performed best on the held-out seven-day testing period.

Therefore, this method was selected for the project's forecasting implementation.

The experiment is based on one generated dataset and one seven-day testing period. Results may differ with another dataset or testing period.

## 7. Possible Improvements

- Use more historical data to identify seasonal and monthly patterns.
- Consider holidays and special college events.
- Experiment with moving averages and weighted averages.
- Retrain the forecasting method when new sales data becomes available.
- Evaluate forecasting accuracy over multiple testing periods.
