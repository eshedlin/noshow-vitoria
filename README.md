# Missed appointments in Vitória: which neighbourhoods have a real problem?

A descriptive analysis of 110,527 medical appointments in public health units in Vitória, Brazil (April to June 2016), asking one question: **where is the no-show problem largest, and are the differences between neighbourhoods real?**

[עברית](README.he.md)

## Findings

1. **The definition decides the ranking before any analysis starts.** About a third of the appointments were booked for the same day, and almost all were attended. Their share ranges from 22% to 53% between neighbourhoods. A comparison should leave them out. Doing so moves neighbourhoods relative to the city by 2.1 percentage points on average (95% CI 2.0 to 2.5). It reshuffles the ranking: the neighbourhood ranked 10th becomes 1st.
2. **Who misses appointments.** Patients aged 12 to 29 miss about 1.7 times as often as those aged 65 and over. Patients enrolled in Bolsa Família, a cash-transfer programme for poor families, miss more often (+4.2 points after adjusting for age). An SMS reminder goes with fewer missed appointments (−5.7 points). Sex shows no clear difference.
3. **The differences between neighbourhoods are mostly real, and mostly unexplained.** About 70% of them exceed chance. Age and programme enrolment explain about a quarter of that part, and the top ten stay the same ten after adjusting for both. Waiting time differs widely between neighbourhoods but explains none of their differences. About half of all the observed differences remain unexplained by anything in the file.

All findings are descriptive associations, not causes.

![Neighbourhoods in the top 10 under either definition, before and after](results/definition/ranks.png)

## Reports

- [Full report](reports/report.md) ([Hebrew](reports/report.he.md)): the question, the definition, the sub-analysis and the limits, in plain language.
- [Results](results/): every table and chart, from the runs described below.

## How it was done

1. **Defining the metric.** "No-show rate" hides six decisions: same-day appointments, duplicates, suspect records, Saturdays, frequent attenders, and counting appointments or patients. Each was written down with its options and a recommendation **before** any result was computed. Then [metric-definition-advisor](https://github.com/eshedlin/metric-definition-advisor), a skill I built for this, measured how far each decision moves the comparison, against a one-point threshold and against chance.
2. **Sub-analysis.** Crude and age-adjusted differences, a linear probability model with all factors together, and indirect standardisation of each neighbourhood for age, programme enrolment and waiting time ([src/subanalysis.py](src/subanalysis.py)). A chance estimate from the bootstrap variance of each neighbourhood's rate.
3. **Uncertainty.** 1,000 bootstrap resamples of patients (a patient can have several appointments), the same resample for every quantity. Bias-corrected intervals where resampling noise biases the estimate.

## Reproduce

```bash
git clone --recurse-submodules https://github.com/eshedlin/noshow-vitoria.git
cd noshow-vitoria
pip install -r requirements.txt
# download KaggleV2-May-2016.csv from https://www.kaggle.com/datasets/joniarroba/noshowappointments
python run_all.py path/to/KaggleV2-May-2016.csv            # about 1 hour
python run_all.py path/to/KaggleV2-May-2016.csv --quick    # a few minutes, 50 resamples, into results_quick/
```

## Limits

- The neighbourhood is where the health unit is, not where the patient lives.
- The file has no cancellations, no time of day and no record of how a no-show was marked.
- Bolsa Família enrolment is the only socioeconomic variable; it marks enrolment, not poverty.
- Six weeks of data from one city in 2016.

## Data and licence

Data: Hoppen, J. (n.d.). *Medical appointment no shows* [Data set]. Kaggle. https://www.kaggle.com/datasets/joniarroba/noshowappointments (CC BY-NC-SA 4.0; not redistributed here). The dataset is often used to predict no-shows (Salazar et al., 2022); here it serves a comparison between neighbourhoods.

Salazar, L. H. A., Leithardt, V. R. Q., Parreira, W. D., da Rocha Fernandes, A. M., Barbosa, J. L. V., & Correia, S. D. (2022). Application of machine learning techniques to predict a patient's no-show in the healthcare sector. *Future Internet, 14*(1), Article 3. https://doi.org/10.3390/fi14010003

Code: MIT licence. Results and reports, derived from the data: CC BY-NC-SA 4.0.

Eshed Lin, epidemiologist.
