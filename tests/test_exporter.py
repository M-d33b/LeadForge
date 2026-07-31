from app.exporters.excel_exporter import ExcelExporter
from app.sources.mock_source import MockSource

source = MockSource()

companies = source.search("Restaurants")

exporter = ExcelExporter()

file = exporter.export(companies)

print(file)