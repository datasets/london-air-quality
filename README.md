Between 2008 and 2018 nitrogen dioxide fell 30% in London's background air (41 to 29 µg/m³) and 18% at the roadside (57 to 47). Monthly roadside and background air-pollution concentrations in London, with average hourly profiles for each month, from January 2008 to July 2019. The source stopped updating the series in August 2019, so this is not a current air-quality feed.

## Data

- `data/monthly-averages.csv`: one row per month, with average pollutant concentrations for roadside and background sites.
- `data/time-of-day-per-month.csv`: one row per month and hour of day in GMT, showing the average concentration for that hour across the month. These are hourly profiles, not individual hourly observations.

The files cover nitric oxide, nitrogen dioxide, oxides of nitrogen, ozone, PM10, PM2.5 and sulphur dioxide. Concentrations are in micrograms per cubic metre (`ug/m3` in the column names). Blank cells mean unavailable observations, not zero. A few roadside sulphur dioxide values are slightly below zero in the source and are kept as published. Month fields use the first day of the month as an ISO date. The chart compares roadside and background nitrogen dioxide from the monthly file.

Nitric oxide and oxides of nitrogen start in January 2010, not 2008. **Don't compare nitric oxide before and after January 2017.** At the roadside, nitric oxide and nitrogen dioxide add up to oxides of nitrogen in almost every month to December 2016; from January 2017 they do so only if nitric oxide is first multiplied by about 1.53. So the source seems to have changed how it expresses nitric oxide, and much of the fall in the roadside figure, from 99 in 2016 to 53 in 2017, comes from that change. The source gives no note on it. Nitrogen dioxide is not affected.

## Source and licence

Source: King's College London, [London Average Air Quality Levels](https://data.london.gov.uk/dataset/london-average-air-quality-levels), published through London Datastore. The source page identifies the data as [Open Government Licence v2.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/2/); retain that attribution when reusing it.

## Preparation and upkeep

`python scripts/build.py` rebuilds both files from the CSV files on London Datastore. Two month labels in the source's monthly file are corrected: a second "Dec-12" row that sits between November 2013 and January 2014 is December 2013, and the last row, labelled "Aug-19", holds July 2019 (it equals the average of July's hourly rows).

Updated on 26 December 2026 to the source's last edition, which adds January to July 2019, revises some late 2018 values and rounds every value to one decimal. The series has ended, so no automatic refresh is scheduled.
