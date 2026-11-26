import openpyxl
wb = openpyxl.Workbook()
ws = wb.active
ws.cell(row=1, column=1, value="富士道太郎")
wb.save("新規資料。xlsx")
