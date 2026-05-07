import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


#Sample data for visualization
line_chart_data = {'Month': ['January', 'February', 'March', 'April', 'May','June'],
    'Sales': [100, 150, 200, 250, 300,400]
}
line_chart_df = pd.DataFrame(line_chart_data)
#display line chart
st.subheader("Sales Over Time(Jan- Jun)")
st.line_chart(line_chart_df.set_index('Month'))

#Sample data for bar chart
bar_chart_data = {
    'Chocolates': ['Dairy Milk', 'Bournville', 'Cadbury', 'KitKat'],
    'Values': [500, 700, 300, 400]

}
bar_chart_df = pd.DataFrame(bar_chart_data)
#display bar chart
st.subheader("Chocolate Sales")
st.bar_chart(bar_chart_df.set_index('Chocolates'))

#Sample data for pie chart
pie_chart_data = {
    'Fruits': ['Apple', 'Banana', 'Orange', 'Grapes'],
    'Sales_Values': [30, 20, 25, 15]
}
pie_chart_df = pd.DataFrame(pie_chart_data)
#display pie chart
st.subheader("Fruit Sales")
st.pyplot(pie_chart_df.set_index('Fruits').plot.pie(y='Sales_Values',
           autopct='%1.1f%%', figsize=(5, 5)).get_figure())