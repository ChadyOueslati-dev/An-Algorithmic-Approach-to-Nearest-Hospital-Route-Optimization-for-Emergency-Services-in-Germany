import folium
import base64

def image_to_base64(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")
# Center of Fulda
fulda_center = [50.5558, 9.6808]

# Hospitals in Fulda
hospitals = [
    {
        "name": "Klinikum Fulda",
        "lat": 50.5479,
        "lon": 9.7006,
        "info": "Pacelliallee 4, 36043 Fulda",
        "image": "images/klinikum.jpg"
    },
    {
        "name": "Herz-Jesu-Krankenhaus Fulda",
        "lat": 50.5589,
        "lon": 9.6895,
        "info": "Buttlarstraße 74, 36039 Fulda",
        "image": "images/herzjesu.jpg"
    },
    {
        "name": "Dalberg Klinik Fulda",
        "lat": 50.5519,
        "lon": 9.6765,
        "info": "Dalbergstraße 5, 36037 Fulda",
        "image": "images/dalberg.jpg"
    }
]

m = folium.Map(location=fulda_center, zoom_start=13)

for hospital in hospitals:
    img_base64 = image_to_base64(hospital["image"])

    popup_html = f"""
    <div style="
        width: 340px;
        font-family: Arial, sans-serif;
        text-align: center;
    ">
        <h3 style="margin-bottom: 10px;">{hospital['name']}</h3>

        <img src="data:image/jpeg;base64,{img_base64}"
             style="
                 width: 300px;
                 height: 200px;
                 object-fit: cover;
                 border-radius: 10px;
                 display: block;
                 margin: 0 auto 12px auto;
             ">

        <p style="
            font-size: 15px;
            margin: 0;
            color: #333;
            line-height: 1.4;
        ">
            <b>Address:</b><br>
            {hospital['info']}
        </p>
    </div>
    """

    folium.Marker(
        location=[hospital["lat"], hospital["lon"]],
        tooltip=hospital["name"],
        popup=folium.Popup(popup_html, max_width=380),
        icon=folium.Icon(color="red", icon="plus-sign")
    ).add_to(m)

m.save("Fulda_Map_Project.html")
print("Map saved successfully")