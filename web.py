import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import altair as alt

# Configure page layout
st.set_page_config(page_title="Streamlit Website", page_icon="🌐", layout="wide")

# Define a function to create the login page
def login_page():
    st.title("Login Page")
    with st.form("login_form"):
        email = st.text_input("Email ID")
        username = st.text_input("password")
        login_button = st.form_submit_button("Login")

        if login_button:
            if email and username:
                st.success(f"Welcome, {username}!")
                st.session_state["authenticated"] = True
            else:
                st.error("Please fill in all fields.")

# Define a function to create the descriptive analysis page
def descriptive_analysis_page():
    st.title("Descriptive Analysis")

    st.markdown("### Project Overview")
    st.write("This section provides an overview of the project and its dataset. Below, we perform a descriptive analysis using Python-based technologies for data processing and visualization.")

    st.markdown("### Technology Description")
    st.write("""
    - *Pandas*: Used for data manipulation and analysis, allowing easy handling of datasets.
    - *NumPy*: Utilized for numerical operations, such as generating random values in the dataset.
    - *Matplotlib*: A versatile library for creating static, interactive, and animated visualizations in Python.
    - *Altair*: A declarative statistical visualization library, used to create interactive and intuitive visualizations.
    The Air Quality Analysis project aims to monitor and analyze air quality data from various sources. The project utilizes Power BI for data visualization and analysis to present actionable insights, such as identifying high-pollution areas, understanding seasonal trends, and forecasting air quality levels.

    """)
    st.write(""" The dataset captures air quality indicators such as AQI, PM2.5, PM10, CO, SO2, and NO2 across multiple locations. The primary objective is to:

Assess pollution severity.
Inform stakeholders about regions requiring mitigation efforts.
Support policymakers in planning air quality improvement measures.

Descriptive Analysis for Air Quality Monitoring and Power BI Integration:
Overview of Air Quality Analysis
Air quality monitoring and analysis are crucial for understanding the impact of pollutants on health, the environment, and overall well-being. The primary goal is to analyze air quality data and provide actionable insights to mitigate pollution levels effectively.

Where is Air Quality Analysis Used?
Urban Planning:

Helps city planners design greener, healthier urban spaces.
Assists in determining locations for industrial zones away from residential areas.
Environmental Conservation:

Supports efforts to conserve ecosystems by monitoring pollution levels near forests, rivers, and other natural habitats.
Health Sector:

Hospitals and healthcare providers use air quality data to study respiratory and cardiovascular disease trends.
Alerts individuals with pre-existing health conditions like asthma during high-pollution periods.
Transportation:

Influences policies for reducing vehicle emissions through electric vehicle adoption and public transportation expansion.
What is the Use of Air Quality Analysis?
Pollution Mitigation:

Identifies high-pollution areas and seasonal trends, enabling targeted interventions.
Policy Development:

Provides policymakers with scientific data to frame regulations for industries and vehicles.
Public Awareness:

Educates citizens about air quality and its health impacts, encouraging lifestyle changes to reduce pollution.
Disaster Preparedness:

Monitors air quality during wildfires, chemical spills, or other environmental disasters for swift action.
Corporate Responsibility:

Enables businesses to assess their carbon footprint and implement eco-friendly practices.
Where Can It Be Used?
Government and Regulatory Bodies:

To enforce air quality standards and monitor compliance with environmental laws.
Educational Institutions:

For research and teaching purposes in environmental science and public health courses.
Non-Governmental Organizations (NGOs):

For advocacy and community projects aimed at improving air quality.
Businesses:

In industries like manufacturing and transportation to optimize operations and reduce emissions.
Smart Cities Initiatives:

Integrates air quality data with IoT devices for real-time monitoring and decision-making.
Who Can Use Air Quality Data?
Policy Makers:

Use the data to draft laws and strategies to improve air quality.
Scientists and Researchers:

Analyze trends and patterns for studies on climate change, public health, and urbanization.
Healthcare Professionals:

Advise patients on precautions based on air quality levels.
Citizens:

Use real-time data to make informed decisions, like avoiding outdoor activities during high-pollution days.
Urban Planners and Architects:

Develop sustainable, eco-friendly cities.
Educational Institutes:

Use it as a teaching tool to educate students about the importance of clean air and sustainability.
Summary
Air quality analysis is an essential tool for understanding and combating the effects of air pollution on the environment and human health. By leveraging platforms like Power BI and Python, stakeholders can visualize and interpret large datasets, enabling data-driven decisions. This ensures cleaner air, healthier communities, and a sustainable future for all
""")




 

# Define a function to create the Power BI dashboard page
def power_bi_dashboard_page():
    st.title("Power BI Dashboard")
    st.write("The embedded Power BI dashboard is displayed below.")

    # Embed the Power BI dashboard
    power_bi_url = "https://app.powerbi.com/view?r=eyJrIjoiMjcwMDhlZGYtM2IzYy00MTM5LThiOTgtM2FmNDhhN2I4YTAzIiwidCI6IjkzZTdlMWRjLTc1NzUtNDc1YS05ZGM5LTA0NjE2MjkyMDYwMyJ9"
    st.components.v1.iframe(power_bi_url, width=800, height=600)

# Main app logic
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False

if not st.session_state["authenticated"]:
    login_page()
else:
    # Sidebar navigation
    pages = {
        "Descriptive Analysis": descriptive_analysis_page,
        "Power BI Dashboard": power_bi_dashboard_page,
    }

    selected_page = st.sidebar.selectbox("Navigate to", list(pages.keys()))

    # Render the selected page
    pages[selected_page]()