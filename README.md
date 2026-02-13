Traffic Accidents in Berlin due to weather changes

Project Description

This project analyzes the relationship between meteorological conditions and traffic accidents in Berlin using a combination of statistical modeling and machine learning techniques. The objective is to quantify how weather variables influence accident frequency and accident severity while controlling for spatial and temporal confounders.

The study integrates official Berlin traffic accident records with hourly meteorological observations to investigate how environmental conditions such as precipitation, snowfall, freezing temperature, wind speed, and daylight influence both the volume and severity distribution of accidents.

Research Objectives

The main objectives of this project are:

To model accident counts while controlling for temporal patterns such as hour of day, month, weekday, and year
To estimate the probability of serious and fatal accidents conditional on total accidents
To quantify the effect of rain, snow, freezing temperature, wind, and darkness on accident severity
To identify spatial heterogeneity across Berlin districts
To evaluate nonlinear interactions between weather and accident risk using ensemble models
To interpret model outputs using SHAP based feature attribution

Data Sources

Traffic Accident Data
The accident dataset originates from official Berlin traffic accident statistics. It includes accident level information on:

Accident severity categories
Lighting conditions
Road surface conditions
Vehicle involvement types
District codes
Temporal variables including year, month, hour, and weekday

The dataset was aggregated to district year month hour weekday level to enable merging with weather data.

Weather Data
Weather data was obtained from an open meteorological source providing hourly observations for Berlin. Variables include:

Temperature at 2 meters
Relative humidity
Total precipitation
Rain and snowfall components
Snow depth
Wind speed and gusts
Mean sea level pressure
Cloud cover
Shortwave radiation
Daylight indicator

Data Engineering and Preprocessing

Accident data preprocessing involved:

Grouping by district code, year, month, hour, and weekday
Computing total accident counts
Computing counts by severity category
Computing counts by lighting condition and road condition
Computing counts by vehicle type
Creating derived ratios such as darkness share and wet road share

Weather data preprocessing involved:

Aggregation to hourly resolution
Calculation of mean, minimum, and maximum temperature
Summation of precipitation components
Creation of binary indicators such as rainy, snowy, freezing, and high wind

The merged dataset was constructed using year, month, hour, and weekday as join keys. This ensures that each accident time unit is aligned with the corresponding meteorological conditions.

Methodology

Exploratory Data Analysis
Descriptive statistics and visualizations were used to examine seasonal patterns, diurnal cycles, district level variation, and vehicle type distribution under different weather conditions.

Count Modeling
A Poisson Generalized Linear Model was used to model accident counts as a function of time variables. This enabled estimation of expected accident levels and identification of districts with elevated standardized incidence ratios.

Severity Modeling
Binomial Generalized Linear Models were applied to model serious and fatal accidents as proportions of total accidents. The response variable was specified as successes and failures, allowing direct estimation of conditional severity probabilities. Covariates included district, year, month, hour, weekday, darkness share, wet share, temperature, freezing indicator, and wind conditions.

Machine Learning Model
A Random Forest classifier was trained to predict high severity accident states. The model captures nonlinear relationships and high order interactions between meteorological and temporal variables.

Model Interpretation
SHAP values were computed using TreeExplainer to quantify feature contributions to predicted severity risk. Global SHAP feature importance was derived from the mean absolute SHAP values, and summary plots were used to interpret directionality and magnitude of feature effects.

Key Findings

Precipitation and wet road conditions significantly increase the probability of serious accidents
Freezing temperatures amplify severity risk, particularly in combination with precipitation
Darkness independently increases accident risk and interacts with rainfall
Temporal factors such as hour of day and month exhibit strong cyclical patterns
District level heterogeneity persists even after controlling for time and weather
Random Forest results confirm nonlinear effects and highlight temperature, precipitation, and darkness as dominant predictors

Conclusion

The analysis demonstrates that weather conditions materially affect both accident frequency and severity in Berlin. Precipitation, freezing temperatures, and low light conditions are consistently associated with increased severity risk. The results suggest the importance of weather responsive traffic management strategies and targeted interventions in vulnerable districts.

Technical Stack

Python
Pandas and NumPy for data manipulation
Matplotlib and Seaborn for visualization
Statsmodels for generalized linear models
Scikit Learn for ensemble modeling
SHAP for model interpretation