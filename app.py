import streamlit as st
import pandas as pd

st.title("🚗 FairShare")
st.write("Divide transport costs among passengers based on their travel distance")

# Input total cost
total_cost = st.number_input("Total Transport Cost (LKR)", min_value=0.0, value=1000.0, step=100.0)

# Number of passengers
num_passengers = st.number_input("Number of Passengers", min_value=1, max_value=20, value=3, step=1)

# Create input fields for each passenger
st.subheader("Passenger Details")

passengers = []
for i in range(num_passengers):
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input(f"Passenger {i+1} Name", value=f"Passenger {i+1}", key=f"name_{i}")
    with col2:
        distance = st.number_input(f"Distance (km)", min_value=0.0, value=10.0, step=1.0, key=f"dist_{i}")
    
    passengers.append({"Name": name, "Distance (km)": distance})

# Calculate cost distribution
if st.button("Calculate Cost Distribution"):
    df = pd.DataFrame(passengers)
    
    # Calculate total distance traveled by all passengers
    total_distance = df["Distance (km)"].sum()
    
    if total_distance > 0:
        # Calculate cost per km
        cost_per_km = total_cost / total_distance
        
        # Calculate each passenger's share
        df["Cost Share (LKR)"] = df["Distance (km)"] * cost_per_km
        df["Cost Share (LKR)"] = df["Cost Share (LKR)"].round(2)
        
        # Display results
        st.success("Cost Distribution Calculated!")
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Total Cost", f"LKR {total_cost:,.2f}")
            #st.metric("Total Distance", f"{total_distance:.2f} km")
        with col2:
            st.metric("Cost per km", f"LKR {cost_per_km:.2f}")
        
        st.subheader("Cost Breakdown")
        st.dataframe(df, use_container_width=True, hide_index=True)
        
        # Verify total
        calculated_total = df["Cost Share (LKR)"].sum()
        #st.info(f"Verification: Total of individual shares = LKR {calculated_total:,.2f}")
        
    else:
        st.error("Total distance must be greater than 0 km")