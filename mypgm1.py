import numpy as np
import pandas as pd
import streamlit as st

st.title("My First Application Using Streamlit!!!!!!Batch is B109")
st.write("This is our Application")

df = pd.DataFrame({
    'first column': [1, 2, 3, 4],
    'second column': [10, 20, 30, 40]
})

## Display the Dataframe
st.write("Here is the dataframe")
st.write(df)

chart_data=pd.DataFrame(
    np.random.randn(20,3),columns=["A","B","C"]
)
#st.bar_chart(chart_data)
#st.scatter_chart(chart_data)
st.balloons()
st.line_chart(chart_data)
