import streamlit as st
import requests
st.title("Wallpaper Viewer")

API_KEY = st.secrets["PEXELS_API_KEY"]
search=st.text_input("Enter wallpaper category")
page= st.number_input("Select page number", min_value=1,step=1,value=1)
is_clicked= st.button('Search',use_container_width=True, type='primary')

if search != "":
    res= requests.get(url= f"https://api.pexels.com/v1/search?query={search}&per_page=20&page={int(page)}",
                      headers={"Authorization": API_KEY})

    if res.status_code == 200  :
        data = res.json()
        photos= data.get("photos", [])
        per_page = 10
        start_number = (int(page) - 1) * per_page + 1
    
        count=start_number
        for photo in photos:
            image_url = photo["src"]["medium"]
            st.write(f"Image {count}")
            st.image(image_url)
            count+=1

        
    
         

    