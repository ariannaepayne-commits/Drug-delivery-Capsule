

import streamlit as st

st.title("Customisation calculator for compartment thicknesses")
st.write("Enter prescription release times for medicine A and Medicine B")

# Inputs
T1 = st.number_input("Release time for Medicine A (hours)")
T2 = st.number_input("Release time for Medicine B (hours)")

# Constants
k = 0.005
thinnest_A = 0.01  # mm
#The lowest possible time of release after injection is always 2 
#hours because the thinnest possible membrane the 3D printer can 
#print is 0.01mm. 0.01/0.005 = 2 hours. 

# Logic
T3 = thinnest_A / 0.005
ingestion_time = T1 - T3
time_diff = T1 - T2
T4 = ingestion_time - T2
thickness_B = T4 * k

# Outputs
st.write(f"Capsule ingestion time: {ingestion_time:.2f} hours")
st.write(f"Time difference between A and B: {time_diff:.2f} hours")
st.write(f"Thickness of compartment A: {thinnest_A:.3f} mm")
st.write(f"Thickness of compartment B: {thickness_B:.3f} mm")