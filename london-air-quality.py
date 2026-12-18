import datetime

from dataflows import PackageWrapper, ResourceWrapper, Flow, load, dump_to_path


def date_formatter(date):
    if str(date).split('-')[0].isdigit():
        return str(date).split(' ')[0]
    elif len(str(date).split('-')[0]) == 4:
        return datetime.datetime.strptime(str(date), '%B-%Y').strftime('%Y-%m') + '-01'
    else:
        return datetime.datetime.strptime(str(date), '%b-%Y').strftime('%Y-%m') + '-01'


def tweak_row(row):
    for key, value in row.items():
        row[key] = str(value)
        if str(value) == '':
            row[key] = None
        if 'Month' in key:
            row[key] = date_formatter(value)
        if value == '.':
            row[key] = None


def set_format_and_name_air_quality(package: PackageWrapper):

    package.pkg.descriptor.update({'name': 'london-air-quality', 'title': 'London air quality, 2008–2018', 'description': "Between 2008 and 2018 nitrogen dioxide fell 30% in London's background air (41 to 29 µg/m³) and 19% at the roadside (57 to 46). Monthly roadside and background concentrations of the main pollutants, with hourly profiles for each month; a frozen 2008–2018 snapshot from King's College London via London Datastore.", 'sources': [{'name': 'King’s College London / London Datastore', 'title': 'London Average Air Quality Levels', 'path': 'https://data.london.gov.uk/dataset/london-average-air-quality-levels'}], 'licenses': [{'name': 'OGL-UK-2.0', 'path': 'https://www.nationalarchives.gov.uk/doc/open-government-licence/version/2/', 'title': 'Open Government Licence v2.0 (as stated by London Datastore)'}], 'upkeep': {'mode': 'frozen', 'snapshot': '2026-12-10'}, 'status': 'structured', 'views': [{'name': 'monthly-nitrogen-dioxide', 'title': "Between 2008 and 2018 nitrogen dioxide fell 30% in London's background air and 19% at the roadside", 'resources': ['monthly-averages'], 'specType': 'vega-lite', 'spec': {'$schema': 'https://vega.github.io/schema/vega-lite/v5.json', 'width': 'container', 'height': 280, 'transform': [{'fold': ['London Mean Roadside Nitrogen Dioxide (ug/m3)', 'London Mean Background Nitrogen Dioxide (ug/m3)'], 'as': ['Setting', 'Concentration']}, {'calculate': "indexof(datum.Setting, 'Roadside') >= 0 ? 'Roadside' : 'Background'", 'as': 'Setting label'}], 'mark': 'line', 'encoding': {'x': {'field': 'Month', 'type': 'temporal', 'title': 'Year', 'axis': {'format': '%Y', 'tickCount': 6}}, 'y': {'field': 'Concentration', 'type': 'quantitative', 'title': 'Nitrogen dioxide (µg/m³)'}, 'color': {'field': 'Setting label', 'type': 'nominal', 'title': None, 'scale': {'domain': ['Roadside', 'Background'], 'range': ['#111827', '#8b929d']}}, 'tooltip': [{'field': 'Month', 'type': 'temporal', 'format': '%Y-%m'}, {'field': 'Setting label', 'type': 'nominal'}, {'field': 'Concentration', 'type': 'quantitative', 'format': '.1f'}]}}}]})

    for resource, name in zip(package.pkg.descriptor['resources'], ['monthly-averages', 'time-of-day-per-month']):
        resource['path'] = 'data/' + name + '.csv'
        resource['name'] = name
        resource['mediatype'] = 'text/csv'
        resource['schema']['primaryKey'] = ['Month'] if name == 'monthly-averages' else ['Month (text)', 'GMT']
        for field in resource['schema']['fields']:
            if field['name'].startswith('Month'):
                field['type'] = 'date'
                field['format'] = 'default'
                field['description'] = 'Observation month, represented by its first day.'
            elif '(ug/m3)' in field['name']:
                field['type'] = 'number'
                field['description'] = 'Mean concentration in micrograms per cubic metre; blank means unavailable.'
            elif field['name'] == 'GMT':
                field['description'] = 'Hour of day in GMT (HH:MM); average for that hour across the month.'

    yield package.pkg
    res_iter = iter(package)
    first: ResourceWrapper = next(res_iter)
    second: ResourceWrapper = next(res_iter)
    yield first.it
    yield second.it
    yield from package


link = 'https://data.london.gov.uk/download/london-average-air-quality-levels/acce7f88-70f0-4fd0-9160-f02a9d96b2c3/' \
       'air-quality-london.xls'

Flow(
    load(link,
         format="xls",
         headers=[1, 2],
         fill_merged_cells=True,
         sheet=3),
    load(link,
         format="xls",
         headers=[1, 2],
         fill_merged_cells=True,
         sheet=4),
    tweak_row,
    set_format_and_name_air_quality,
    dump_to_path(),
).process()
