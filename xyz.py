# x=float(input("enter the weight :"))
# y=float(input("enter the height :"))
# z=x/(y**2)
# print(z)

import streamlit as st
weight=st.number_input("enter the weight :")
height=st.number_input("enter your height :")
if st.button("Calculate"):
    bmi = weight / (height ** 2)
    st.write(bmi)