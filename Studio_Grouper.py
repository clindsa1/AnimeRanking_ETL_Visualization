#Desc: Combines child Studios into their parent Studio
#       Currently saves to a new temporary workbook
#Note: This can only handle 1 child level, so some studios will still be separated

import openpyxl

#Open workbook that just has Studio data
workbook = openpyxl.load_workbook("Studio_Group_Test.xlsx")
sheet = workbook["Raw"]

rows_to_delete = []

for row_idx, row in enumerate(sheet.iter_rows(values_only=True), start=1):
    Name, Total, Count, Avg = row  #unpack values into variables
    if Name.find(',') > 0: #found a Child Studio
        root = Name[:Name.find(',')]
        #Search for Parent Studio
        for idx, cell in enumerate(sheet.iter_rows(min_col=1, max_col=1, values_only=True), start=1):
            if cell[0] == root: #found Parent Studio
                rows_to_delete.append(row_idx) #add row to be deleted

                #Update Parent Studio
                total = float(sheet.cell(idx, 2).value) + float(sheet.cell(row_idx, 2).value)
                cnt = float(sheet.cell(idx, 3).value) + float(sheet.cell(row_idx, 3).value)
                sheet.cell(row=idx, column=2, value=total)
                sheet.cell(row=idx, column=3, value=cnt)

#Remove Child Studios
rows_to_delete.reverse() #so we start from the bottom
for row_num in rows_to_delete:
    sheet.delete_rows(row_num)

#Save to a different file so I can copy the data over
workbook.save(filename="Temp.xlsx")
