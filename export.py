from openpyxl import Workbook

def export_stock_to_excel(stock_data, filename='inventory_report.xlsx'):
    wb = Workbook()
    ws = wb.active
    ws.title = "Stock Report"

    headers = ["ID", "Item Name", "Supplier", "Quantity", "Reorder Level"]
    ws.append(headers)

    for row in stock_data:
        ws.append(row)

    wb.save(filename)
