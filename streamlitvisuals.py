# Tänne visualisoinnin koodi

import streamlit as st
import pandas as pd
import folium 
from streamlit_folium import st_folium

# Esimerkki miten implementtaa URL
# "En arvioi tehtävää, jos siinä on käytetty paikallisia hakemistopolkuja tai jokin muu syy estää sen suoran ajamisen." 
url = "https://raw.githubusercontent.com/ilpovirt/streamlit_map/main/GPSdata.csv"
df = pd.read_csv(url)


#Määrittele havainnoista kurssilla oppimasi perusteella seuraavat asiat ja esitä ne numeroina visualisoinnissasi:
#- Askelmäärä laskettuna suodatetusta kiihtyvyysdatasta
#- Askelmäärä laskettuna kiihtyvyysdatasta Fourier-analyysin perusteella
#- Keskinopeus (GPS-datasta)
# Kuljettu matka (GPS-datasta)
# Askelpituus (lasketun askelmäärän ja matkan perusteella)

st.title("Kävelylenkin statistiikat")

st.write("Askelmäärä laskettuna suodatuksen avulla:")
st.write("Askelmäärä laskettuna fourier-analyysin perusteella:")
st.write("Keskinopeus:")
st.write("Kuljettu matka:")
st.write("Askelpituus:")

# Ylapuolella siis ne numeroina esitetyt, sensordatassa funktiot jotka laskee datat, askeleet jne.

# Tässä kohtaa suodatetun kiihtyvyysdatan y mikä lie komponentti


# Sen jälkeen tehospektri (psd esimerkki koodissa, sensor_data tiedostossa)



# VVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVV
#***********************************************

# KARTTA KOODI

#Create a map where the center is at start_lat start_long and zoom level is defined
start_lat = df['Latitude (°)'].mean()
start_long = df['Longitude (°)'].mean()
map = folium.Map(location = [start_lat,start_long], zoom_start = 14)

#Draw the map
folium.PolyLine(df[['Latitude (°)','Longitude (°)']], color = 'blue', weight = 3.5, opacity = 1).add_to(map)

#Define map dimensions and show the map
st_map = st_folium(map, width=900, height=650)
