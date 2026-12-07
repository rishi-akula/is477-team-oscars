# IS 477 Course Project - Team Oscars

Team Oscars course project for IS 477, Fall 2026.

## Data Cleaning 

Before integrating our three datasets, we ran a data quality assessment to identify any inconsistencies or issues that could impact our analysis. Since our datasets came from three different government agencies, there were differences in how the data was structured, formatted, and reported. We used Python to develop a reproducible cleaning process that addressed these differences and ensured that the variables being used in our analysis were consistently formatted across all three sources. The cleaning process was used in our cleaning script, with additional  functions in the common.py file.

One of the first challenges we faced was acquiring and organizing the Census data. Our original attempt to acquire the data through the Census API was unsuccessful, so we instead downloaded the 2019–2023 ACS five-year estimates directly from the Census Bureau. Since median household income and educational attainment were provided in separate tables, we developed a Python script to extract the variables we needed and combine the two datasets using county FIPS codes. This involved excluding descriptive header rows, selecting county-level observations, and extracting the last five digits of the geographic identifier to obtain each county's FIPS code. Both Census datasets contained 3,222 county observations, all were successfully matched.

Another important step in our cleaning process was standardizing county FIPS codes across the three data sources. Since FIPS codes served as the common identifier between our datasets, it was important that each code was consistently represented as a five-digit value. Our cleaning script removed unnecessary whitespace and restored leading zeros where necessary. We also implemented checks to identify invalid identifiers and duplicate county records. Rather than automatically removing duplicate observations, our script was designed to return an error if duplicates were identified to prevent counties from being incorrectly matched during integration. Based on our initial data quality assessment, no duplicate FIPS codes were identified across the three datasets.

We also addressed inconsistencies in how numerical and missing values were represented. Our cleaning process removed unnecessary commas from numerical values, converted values into a consistent numerical format, and standardized different missing-value indicators into empty values. Before integration, we identified one missing observation for adult mental distress and two missing observations for median household income. There were no missing unemployment or educational attainment values within their respective staged datasets. We chose not to replace these missing observations with estimated values because doing so could introduce additional assumptions and potentially influence the relationships identified in our analysis.

Additionally, we implemented validation checks to identify negative values, non-finite numerical values, and percentages outside the range of 0 to 100. Our initial assessment did not identify any invalid numerical values within the staged datasets. While these checks helped ensure that the values being used were within reasonable ranges, they do not independently confirm the accuracy of every observation reported by the original sources.

We also made sure that the time periods represented by each dataset aligned as closely as possible. The CDC and BLS datasets represented observations from 2023, while the Census dataset contained pooled estimates from 2019 through 2023. Our cleaning script validated these reference periods to ensure that observations outside our intended time frame were not included. Although the Census estimates do not exclusively represent 2023, we retained their original reference period throughout the cleaning and integration process.

After cleaning the datasets, we used a full outer join to integrate the three sources based on county FIPS codes. This allowed us to retain unmatched counties and identify differences in geographic coverage rather than immediately removing observations that were not present across all three sources. Our integrated dataset contained 3,222 unique geographic identifiers, of which 2,956 were present across all three sources. After excluding an additional three counties with incomplete numerical observations, we obtained a final analysis sample of 2,953 counties. This represented approximately 91.65% of the geographic records in our integrated dataset.

By using a complete-case sample, we were able to ensure that each of the three socioeconomic factors was evaluated using the same set of counties. We documented the cleaning operations in our cleaning log and recorded the results of integration in our post-integration quality assessment. Overall, these steps helped improve the consistency, transparency, and reproducibility of our data while preparing it for analysis.

## Findings 
After cleaning and integrating our three datasets, we were able to analyze the relationships between unemployment, median household income, educational attainment, and adult mental distress across 2,953 U.S. counties. To answer our research questions, we used Pearson correlation coefficients to measure the direction and strength of the linear relationship between each socioeconomic factor and adult mental distress. Each county was weighted equally, and we used the same sample of counties across all three comparisons to ensure that differences in the correlation coefficients were not influenced by differences in sample composition. Our numerical results can be found in associations.json.

The first relationship we examined was between unemployment and adult mental distress. Our analysis produced a Pearson correlation coefficient of approximately 0.397, indicating a moderate positive relationship between the two variables. This suggests that counties with higher unemployment rates generally tend to experience higher levels of adult mental distress. One possible explanation for this relationship is that unemployment can contribute to financial uncertainty and additional stress. However, unemployment had the weakest association with adult mental distress out of the three socioeconomic factors included in our analysis.

The second relationship we examined was between median household income and adult mental distress. Our analysis produced a correlation coefficient of approximately -0.670, indicating a moderately strong negative relationship. This suggests that counties with higher median household incomes generally tend to experience lower levels of adult mental distress. One possible explanation is that higher household incomes may provide individuals with greater financial stability and access to resources that can help reduce stress. Median household income had the strongest individual association with adult mental distress out of the three variables we examined.

The final socioeconomic factor we analyzed was educational attainment, which was measured as the percentage of adults aged 25 and older with a bachelor's degree or higher. Our analysis produced a correlation coefficient of approximately -0.652, also indicating a moderately strong negative relationship with adult mental distress. This suggests that counties with higher levels of educational attainment generally tend to experience lower levels of mental distress. Educational attainment had the second strongest association, with a correlation coefficient that was relatively close in magnitude to that of median household income.

When comparing the absolute values of the three correlation coefficients, we found that median household income had the strongest individual association with adult mental distress, followed closely by educational attainment and then unemployment. These findings suggest that broader socioeconomic conditions, particularly household income and educational attainment, have stronger linear relationships with county-level mental distress than unemployment alone within our sample.

While our findings provide insight into the relationships between socioeconomic conditions and adult mental distress, there are limitations to our analysis. Since we used county-level observational data and examined each variable separately, we cannot establish causation, draw conclusions about individual-level relationships, or determine whether one factor has a stronger association after controlling for the others. Additionally, differences in geographic coverage and the exclusion of counties with incomplete observations may have influenced our results. Despite these limitations, our analysis provides a better understanding of how socioeconomic factors relate to adult mental distress across the counties included in our study.

![Unemployment vs. Adult Mental Distress](outputs/figures/unemployment.png)

*Figure 1. Relationship between unemployment and adult mental distress across 2,953 U.S. counties (r = 0.397).*

[Visualization Script](scripts/Visualization.py)

## Team members

- Rishi Akula
- Nithin Talasila
- Joshua Ahrens
- Tito Gavin
