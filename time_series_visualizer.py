import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()
import numpy as np
if not hasattr(np, "float"): np.float = float



# Import data (Make sure to parse dates. Consider setting index column to 'date'.)
df = pd.read_csv('fcc-forum-pageviews.csv') #importing the data
df['date'] = pd.to_datetime(df['date']) #transforming it into the datetime type
df = df.set_index('date') #defyning it as an index 


# Clean data
df = df[
    (df['value'] >= df['value'].quantile(0.025)) & 
    (df['value'] <= df['value'].quantile(0.975))]
# filtering out days when the page views were in the top 2.5% of the dataset or bottom 2.5% of the dataset

def draw_line_plot():
    fig, ax = plt.subplots(figsize=(12, 6)) #creating figures and axes 
    
    # Draw line plot
    ax.plot(df.index, df['value'], color='red', linewidth=2, linestyle='solid')
    # x-axes: df.index
    #y-axes: value
    #color is to define the color of the line and the linewidth and linestyle are also aesthetics things for our graph
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019') #these three are just for the titles

    # Save image and return fig (don't change this part)
    fig.savefig('line_plot.png')
    return fig

def draw_bar_plot():
    # Copy and modify data for monthly bar plot
    df_bar = df.copy().reset_index() #now we have the colunm "date" again, in this copy of the df
    df_bar['year'] = df_bar['date'].dt.year #new colunm for the copy of the df -> colunm "year"
    df_bar['month'] = df_bar['date'].dt.month_name() #new colunm for the copy of the df -> colunm "month"
    df_pivot = df_bar.pivot_table( values='value', index='year', columns='month', aggfunc='mean') 
    #values = colunms to aggregate, that will be the page views, since it's the information we need to transform, to see te avarege 
    #year as in index, because in this way, every year is a row
    #colunms: what will b ethe colunms of the table, in this case, each colunm will be one month
    #aggfunc: which maths operation will be applied for when there is more than one value for each month
    month_order = ['January','February','March','April','May','June','July','August','September','October','November','December']
    df_pivot = df_pivot[month_order] #putting them in order, so the tests works 

    
    fig, ax = plt.subplots(figsize=(12, 6)) # creating the figure and axes object, with a specific size 
    df_pivot.plot(kind='bar', ax=ax) #using the new df to plot the bar chart
    
    ax.set_xlabel('Years') #x = years
    ax.set_ylabel('Average Page Views') #y = average page views
    ax.legend(title='Months') #legend = months 


    # Save image and return fig (don't change this part)
    fig.savefig('bar_plot.png')
    return fig

def draw_box_plot():
    # Prepare data for box plots (this part is done!)
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]

    
    month_order = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'] #putting the months in order, so the tests works 


    fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(18, 6)) #creating a figure with 2 subplots (by the "ncols")


    # Draw box plots (using Seaborn)
    
    sns.boxplot(data=df_box, x='year', y='value', ax=axes[0]) #year box plot
#ax=axes[0]: the zero is to identify it being the subplot from the left (the first one)
    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')
#same logic as already used before during this code

     
    sns.boxplot(data=df_box, x='month', y='value', order=month_order, ax=axes[1]) #month box plot

#ax=axes[1]: the one is to identify it being the subplot from the right (the second one)

    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')
#same logic as already used before during this code
    
    fig.tight_layout() # adjusting layout to prevent texts overlaps



    # Save image and return fig (don't change this part)
    fig.savefig('box_plot.png')
    return fig
