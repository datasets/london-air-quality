Between 2008 and 2018 nitrogen dioxide fell 30% in London's background air (41 to 29 µg/m³) and 19% at the roadside (57 to 46). Monthly roadside and background air-pollution concentrations in London, with average hourly profiles for each month. This frozen snapshot covers January 2008 to December 2018; it is not a current air-quality feed.

## Data

- `data/monthly-averages.csv`: one row per month, with average pollutant concentrations for roadside and background sites.
- `data/time-of-day-per-month.csv`: one row per month and hour of day in GMT, showing the average concentration for that hour across the month. These are hourly profiles, not individual hourly observations.

The files cover nitric oxide, nitrogen dioxide, oxides of nitrogen, ozone, PM10, PM2.5 and sulphur dioxide. Concentrations are in micrograms per cubic metre (`ug/m3` in the column names). Blank cells mean unavailable observations, not zero. Month fields use the first day of the month as an ISO date. The chart compares roadside and background nitrogen dioxide from the monthly file.

## Source and licence

Source: King's College London, [London Average Air Quality Levels](https://data.london.gov.uk/dataset/london-average-air-quality-levels), published through London Datastore. The source page identifies the data as [Open Government Licence v2.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/2/); retain that attribution when reusing it. The source catalogue has a later ending date than the frozen files here.

## Preparation and upkeep

Frozen snapshot, recorded 10 December 2026; no automatic refresh is scheduled. The historical extraction script `london-air-quality.py` reads the monthly and time-of-day worksheets of the source workbook using Python and `dataflows`. A new extraction should be checked against the source, validated and recorded as a new snapshot before replacing these files.
