
#Desc: Find unique Genres used to describe shows
#Note: For simplicity Workbook must be in same folder as this code
#		The show data and 2 empty sheets must be in the Workbook

import openpyxl

#Open workbook that just has show data
workbook = openpyxl.load_workbook("Distinct_Genre_Test.xlsx")
#has data from CSV
sheet = workbook["All Shows"]
#empty sheets
groups = workbook["Genre Groupings"]
themes = workbook["Individual Genres"]

Distinct_Genre_Groups = {} #any individual and comma joined value listed in Genre
Distinct_Genres = {} #individual Genres extracted from the distinct groups

#Column "M" index 13 is Genre
for row_idx, row in enumerate(sheet.iter_rows(min_col=13, max_col=13, values_only=True), start=2):
    if row[0] in Distinct_Genre_Groups:
        #increment
        cnt = Distinct_Genre_Groups[row[0]] + 1
        Distinct_Genre_Groups.update({row[0] : cnt})
    else:
        Distinct_Genre_Groups.update({row[0] : 1}) #add new Genre

#Get distinct Genres from Groups
for key, val in Distinct_Genre_Groups.items():
    groups.append([key, val]) #Update the Genre_Groups sheet
    for genre in key.split(', '): #comma separated string
        if genre in Distinct_Genres:
            #increment
            cnt = Distinct_Genres[genre] + 1
            Distinct_Genres.update({genre : cnt})
        else:
            Distinct_Genres.update({genre : 1}) #add new Distinct Genre

#Get Show Count for Disticnt Genres
for dist, gv in Distinct_Genres.items():
    total = 0
    for group, cnt in Distinct_Genre_Groups.items():
        if dist in group:
            total += cnt
    themes.append([dist, gv, total]) #Update the Individual Genres sheet

#Save
workbook.save(filename="Distinct_Genre_Test.xlsx")
