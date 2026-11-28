
#Desc: Extract and box plot Score grouped by Studio data
#Note: For simplicity SpreadSheet must be in same folder as this code

import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import pandas as pd

#Load data
excel_file = "Dashboard_Draft.xlsx"
df1 = pd.read_excel(excel_file, sheet_name="All Shows", usecols=["Score"])
df2 = pd.read_excel(excel_file, sheet_name="Score by Studio", usecols=["Average"])
df3 = pd.read_excel(excel_file, sheet_name="Parent Studios", usecols=["Average"])

#Gather data
a = df1["Score"].dropna().to_numpy() #Score column, without NaNs, to numpy array
s = df2["Average"].dropna().to_numpy()
p = df3["Average"].dropna().to_numpy()
data = [s, p] #combine

#Create plot
fig, ax = plt.subplots(figsize=(8, 4))
boxplot_dict = ax.boxplot(data,
                label=["By Studio", "By Parent"],
                vert=False, patch_artist=True,
                showfliers=True, #show outliers
                showmeans=True #show median and mean
                )

#Make it pretty
ax.set_title('Average Scores')
#Set major ticks (whole numbers) and minor ticks (quarters)
ax.xaxis.set_major_locator(ticker.MultipleLocator(1.0))
ax.xaxis.set_minor_locator(ticker.MultipleLocator(0.25))
ax.set_yticklabels(["By Studio", "By Parent"]) #use these words instead of numbers
plt.legend([boxplot_dict['medians'][0], boxplot_dict['means'][0]], ['median', 'mean'])
#Set grid lines
ax.grid(True, which='major', linestyle='-', linewidth=0.75)
ax.grid(True, which='minor', linestyle=':', linewidth=0.5, alpha=0.7)

ax.set_xlim(1.5, 9.5) #scale graph to match catagory chart

#Display the plot
plt.tight_layout()
plt.show()
