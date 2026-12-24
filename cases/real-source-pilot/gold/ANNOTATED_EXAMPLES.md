# Real-source question/answer key | evaluators only

The JSON is the authoritative structured record. During blind answering, do not provide this file, the gold dataset, the editorial log or challenge cases. Observations are paraphrased evidence and factual table cell transcriptions.

## RQ001 | summarization

**Question:** In no more than three sentences, summarize the November 2024 labor-market headline, the reported job changes in health care, leisure and hospitality, government, social assistance and retail trade, and the reason for the increase in transportation equipment manufacturing.

**Reference answer:** Nonfarm payroll employment increased by 227,000, while the unemployment rate changed little at 4.2%. Health care added 54,000 jobs, leisure and hospitality 53,000, government 33,000 and social assistance 19,000; retail trade lost 28,000. Transportation equipment manufacturing added 32,000 jobs as workers returned from a strike.

**Supporting evidence:**
- RQ001-E01: physical page 1 | Opening summary above charts | First paragraph, headline measures and industry direction. November nonfarm payroll change +227,000; unemployment rate 4.2%, described as little changed; four growth industries and retail losses. (https://www.bls.gov/news.release/archives/empsit_12062024.pdf#page=1)
- RQ001-E02: physical page 2 | Establishment Survey Data | Health care paragraph and immediately following leisure/hospitality paragraph. Health care +54,000 jobs; leisure and hospitality +53,000 jobs in November. (https://www.bls.gov/news.release/archives/empsit_12062024.pdf#page=2)
- RQ001-E03: physical page 3 | Continuation of Establishment Survey Data | First four paragraphs on government, transportation equipment manufacturing, social assistance and retail. Government +33,000; transportation equipment manufacturing +32,000 because workers returned from strike; social assistance +19,000; retail -28,000. (https://www.bls.gov/news.release/archives/empsit_12062024.pdf#page=3)

**Required points**
- Payroll +227,000 and unemployment 4.2%, described as little changed. [RQ001-E01]
- Health care +54,000 and leisure/hospitality +53,000. [RQ001-E02]
- Government +33,000, social assistance +19,000, and retail -28,000. [RQ001-E03]
- Transportation equipment manufacturing increase attributed to workers returning from strike. [RQ001-E03]

**Acceptable variants:** Equivalent concise paraphrases; 227k, 54k, 53k, 33k, 19k, -28k and similar number formatting; 32,000 optional unless explicitly included and then it must be correct.

**Examples to reject:** Treat 227,000 as a change in household employment.; Conflate retail losses with hospitality gains.; Claim transportation equipment growth reflects new hires unrelated to the documented strike return.

**Rationale:** Integrate a headline and sector-level details from multiple narrative pages, distinguishing payroll employment and unemployment measures.

## RQ002 | location

**Question:** Which two geographic outlying areas does the note below Table A-7 explicitly name as examples in its definition of the native-born population?

**Reference answer:** Puerto Rico and Guam.

**Supporting evidence:**
- RQ002-E01: physical page 18 | Table A-7, note below the table | Definition of native born; examples of U.S. outlying areas. The note names Puerto Rico and Guam as examples; this is a geographic-name extraction, not a question about page location. (https://www.bls.gov/news.release/archives/empsit_12062024.pdf#page=18)

**Required points**
- Puerto Rico and Guam, both identified. [RQ002-E01]

**Acceptable variants:** Either order; capitalization and punctuation differences acceptable.

**Examples to reject:** Only Puerto Rico.; A different U.S. territory not named in the note.; The geographic region of the PDF's publisher.

**Rationale:** Retrieve named places in a table footnote without inferring territorial status or rules from external knowledge.

## RQ003 | comparison

**Question:** Using seasonally adjusted Summary table A, compare the number of unemployed people and the overall unemployment rate in October and November 2024. Report both months and the change for each, with units.

**Reference answer:** Unemployment rose from 6,984 thousand (6.984 million) to 7,145 thousand (7.145 million), an increase of 161,000 people. The overall unemployment rate rose from 4.1% to 4.2%, an increase of 0.1 percentage point.

**Supporting evidence:**
- RQ003-E01: physical page 4 | Summary table A. Household data, seasonally adjusted | Employment status > Unemployed; Oct. 2024, Nov. 2024, Change from Oct. 2024–Nov. 2024. The table labels counts in thousands. (https://www.bls.gov/news.release/archives/empsit_12062024.pdf#page=4)
- RQ003-E02: physical page 4 | Summary table A. Household data, seasonally adjusted | Employment status > Unemployment rate (overall); same three columns. The rate is a percentage, not a count in thousands. (https://www.bls.gov/news.release/archives/empsit_12062024.pdf#page=4)

**Required points**
- October 6,984 thousand; November 7,145 thousand; rise 161 thousand people. [RQ003-E01]
- October 4.1%; November 4.2%; rise 0.1 percentage point. [RQ003-E02]

**Acceptable variants:** 6,984,000 and 7,145,000; 6.984m to 7.145m; +0.1 pp; 10 basis points.

**Examples to reject:** Report 161 people, not 161,000.; Describe 0.1 percentage point as a 0.1% relative change.; Read September or November 2023 instead of October 2024.

**Rationale:** Read correct row, two adjacent period columns and change column, then distinguish count and rate units.

## RQ004 | fact_based

**Question:** For all employees on private nonfarm payrolls, what were average hourly earnings in November 2024, the over-the-month increase in dollars and percent, and the change over the preceding 12 months?

**Reference answer:** $35.61 per hour; up $0.13 (13 cents) or 0.4% over the month, and up 4.0% over the preceding 12 months.

**Supporting evidence:**
- RQ004-E01: physical page 3 | Continuation of Establishment Survey Data | Paragraph on average hourly earnings immediately before workweek discussion; first two sentences. All private nonfarm payroll employees: $35.61; monthly increase 13 cents / 0.4%; 12-month increase 4.0%. Distinct subgroup in next sentence has $30.57. (https://www.bls.gov/news.release/archives/empsit_12062024.pdf#page=3)

**Required points**
- $35.61 per hour for all employees on private nonfarm payrolls. [RQ004-E01]
- Monthly increase $0.13 or 13 cents and 0.4%. [RQ004-E01]
- 12-month increase 4.0%. [RQ004-E01]

**Acceptable variants:** USD 35.61; US$0.13; 4% is acceptable for 4.0%. Keep all employee group and time periods clear.

**Examples to reject:** $30.57 (production and nonsupervisory subgroup).; 13 dollars rather than 13 cents.; Swap 0.4% and 4.0% periods.

**Rationale:** Retrieve several clearly scoped facts in a single paragraph while rejecting adjacent subgroup distractors.

## RQ005 | multi_hop

**Question:** Using the November 2024 release's seasonally adjusted figures, compare the October-to-November household-survey change in employed persons with the establishment-survey change in total nonfarm payroll jobs. Using FAQ 1, report each survey's approximate threshold for a statistically significant month-to-month employment change and identify which observed change reaches its respective threshold in absolute magnitude.

**Reference answer:** Household employment fell by 355,000 people (from 161,496 thousand to 161,141 thousand), below its approximate 600,000 threshold in absolute magnitude. Establishment payroll jobs rose by a preliminary 227,000, above the approximate 130,000 threshold. On the release's stated approximate criteria, only the establishment-survey change reaches its own threshold.

**Supporting evidence:**
- RQ005-E01: physical page 4 | Summary table A. Household data, seasonally adjusted | Employment status > Employed; Oct. 2024, Nov. 2024, Change from Oct. 2024–Nov. 2024. Household employment is a number of people; the signed change is -355 thousand. (https://www.bls.gov/news.release/archives/empsit_12062024.pdf#page=4)
- RQ005-E02: physical page 5 | Summary table B. Establishment data, seasonally adjusted | Employment by selected industry > Total nonfarm; Nov. 2024p; over-the-month change, in thousands; footnote p means preliminary. November payroll employment change +227 thousand; p identifies a preliminary value. (https://www.bls.gov/news.release/archives/empsit_12062024.pdf#page=5)
- RQ005-E03: physical page 6 | Frequently Asked Questions, question 1 | First paragraph: month-to-month margin of error and approximate threshold discussion. Establishment threshold about 130,000; household threshold about 600,000. The former has the smaller month-to-month margin of error. (https://www.bls.gov/news.release/archives/empsit_12062024.pdf#page=6)

**Required points**
- Household change -355,000 employed people; magnitude 355,000. [RQ005-E01]
- Establishment change +227,000 nonfarm payroll jobs; not a total level. [RQ005-E02]
- Approximate thresholds: household 600,000; establishment 130,000. [RQ005-E03]
- Only establishment reaches the approximate threshold: compare 355,000<600,000 and 227,000>130,000. [RQ005-E01, RQ005-E02, RQ005-E03]

**Acceptable variants:** -355k people and +227k jobs with correct threshold assignment; equivalent absolute-value comparisons; preliminary qualifier preferred, if omitted do not claim finality.

**Examples to reject:** Reverse the thresholds or compare both changes to one threshold.; Call both changes statistically significant.; Treat household people and payroll jobs as interchangeable counts or infer a contradiction.; Claim a formal test or precise confidence level was independently run.

**Rationale:** Join two different tables with a separate methodological FAQ. Preserve signs, units, survey definitions and approximate nature of the published criteria.

## RQ006 | reasoning

**Question:** Using only the November 2024 values shown in seasonally adjusted Summary table A, calculate the percentage of unemployed people whose unemployment duration was 27 weeks and over. Round to one decimal place and show the numerator and denominator. Treat the result as an approximation from the displayed estimates.

**Reference answer:** Approximately 23.2%: 1,661 thousand divided by 7,145 thousand, multiplied by 100 = 23.247...%, rounded to 23.2%.

**Supporting evidence:**
- RQ006-E01: physical page 4 | Summary table A. Household data, seasonally adjusted | Duration of unemployment > 27 weeks and over; Nov. 2024 column. Long-duration unemployed count in November; not the change column. (https://www.bls.gov/news.release/archives/empsit_12062024.pdf#page=4)
- RQ006-E02: physical page 4 | Summary table A. Household data, seasonally adjusted | Employment status > Unemployed; Nov. 2024 column. Overall unemployed count is the requested denominator. (https://www.bls.gov/news.release/archives/empsit_12062024.pdf#page=4)
- RQ006-E03: physical page 4 | Summary table A, bottom note | Seasonal-adjustment note beneath the table. Independent adjustment means component details need not sum exactly to totals; treat ratio as an approximation from displayed estimates. (https://www.bls.gov/news.release/archives/empsit_12062024.pdf#page=4)

**Required points**
- Numerator 1,661 thousand in November. [RQ006-E01]
- Denominator 7,145 thousand unemployed in November. [RQ006-E02]
- Compute 1,661 / 7,145 x 100 and round to about 23.2%. [RQ006-E01, RQ006-E02]
- Do not present the computed value as exact unrounded population truth. [RQ006-E03]

**Acceptable variants:** 1,661,000/7,145,000; 23.247% intermediate; final rounded percentage 23.2%. The units cancel.

**Examples to reject:** Use the entire civilian labor force as denominator.; Use 1,608 from October or 53 from the change column.; Use 23.3% or report 0.232 as if it were a percent.

**Rationale:** Calculate a ratio from two rows of an actual table, using the same month and units; distinguish computed from official independently adjusted values.

## RQ007 | contextual

**Question:** An employee still has a job but misses the entire household-survey reference week because of unusually severe weather and receives no pay for the entire relevant establishment-survey reference pay period. In a second case, everything is the same except the employee receives one hour of pay during that pay period. How would each survey count the employee in each case, and does the FAQ say the aggregate payroll employment effect of extreme weather can be quantified precisely?

**Reference answer:** In both cases the household survey counts the employee as employed, because the missed week is weather-related regardless of pay. The establishment survey does not count the employee in the first case (no pay for the entire pay period) but counts the employee in the second case (one paid hour). The FAQ says the aggregate effect on payroll employment cannot be quantified precisely.

**Supporting evidence:**
- RQ007-E01: physical page 7 | Frequently Asked Questions, question 8 | Second paragraph, payroll employment and no-pay/paid-hour rule. Precise quantification of weather's payroll employment effect is not possible; missing work without pay throughout the pay period is required to reduce payroll employment; any pay in period, including one hour, counts. (https://www.bls.gov/news.release/archives/empsit_12062024.pdf#page=7)
- RQ007-E02: physical page 7 | Frequently Asked Questions, question 8 | Third paragraph, household survey reference week. Entire weather-related week missed: employment status retained whether paid or unpaid. (https://www.bls.gov/news.release/archives/empsit_12062024.pdf#page=7)
- RQ007-E03: physical page 7 | Frequently Asked Questions, question 8 | First and third paragraphs, reference periods. Establishment uses the pay period including the 12th; household generally uses the calendar week including the 12th. (https://www.bls.gov/news.release/archives/empsit_12062024.pdf#page=7)

**Required points**
- Household survey counts both cases as employed. [RQ007-E02]
- Establishment survey excludes full pay-period no-pay absence and includes one-hour paid alternative. [RQ007-E01]
- Cannot quantify aggregate weather impact on payroll estimates precisely. [RQ007-E01]

**Acceptable variants:** 'Included/excluded from payroll employment counts'; 'employed in both CPS cases.' Do not label the payroll exclusion as household unemployment.

**Examples to reject:** No pay means not employed in both surveys.; One paid hour is insufficient for payroll employment.; Conclude exact aggregate job loss from an individual case.

**Rationale:** Apply a document-specific rule to two novel hypothetical situations while respecting different reference periods and the limits of aggregate inference.
