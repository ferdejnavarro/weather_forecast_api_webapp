import streamlit as st
import plotly.express as px
from backend import get_data

# Webpage layout
st.title('Weather Forecast')
place = st.text_input('City name: ',value='Tokyo')
days = st.slider('Forecast Days', min_value=1, max_value=5, value=1,
                 help='Select the number of days you want to forecast from today')

option = st.selectbox('Select data to view:',
                      ('Temperature', 'Weather'))


if place:
    # Get temperature or sky data
    try:
        filtered_data = get_data(place, days)
        st.subheader(f'{option} Forecast for the next {days} days in {place}')

        if option == 'Temperature':
            temperatures = [dict['main']['temp'] / 10 for dict in filtered_data]
            dates = [dict['dt_txt'] for dict in filtered_data]
            # Create temperature plot
            figure = px.line(x=dates, y=temperatures, labels={'x': 'Date', 'y': 'Temperature (C)'})
            st.plotly_chart(figure)

        if option == 'Weather':
            images = {'Clear': 'images/clear.png', 'Clouds': 'images/cloud.png',
                      'Rain': 'images/rain.png', 'Snow': 'images/snow.png'}
            sky_conditions = [dict['weather'][0]['main'] for dict in filtered_data]
            image_paths = [images[condition] for condition in sky_conditions]
            st.image(image_paths, width=170)

    except KeyError as e:
        st.error('Please select an existing city.')


