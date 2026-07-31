from openpyxl import Workbook


class ExcelExporter:

    def export(self, companies, filename="companies.xlsx"):

        workbook = Workbook()

        sheet = workbook.active

        sheet.append([
            "Name",
            "Website",
            "Phone",
            "Email",
            "Address"
        ])

        for company in companies:

            sheet.append([
                company.name,
                company.website,
                company.phone,
                company.email,
                company.address
            ])

        workbook.save(filename)

        return filename