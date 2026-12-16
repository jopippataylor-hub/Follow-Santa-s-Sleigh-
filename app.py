import math
import streamlit as st
import folium
from streamlit_folium import st_folium

st.set_page_config(page_title="Santa's Christmas World Tour", page_icon="🎅", layout="wide")

QUESTIONS = [
 {"question":"The Eiffel Tower is one of the world's most famous landmarks. In which city will you find it?","city":"Paris","country":"France","lat":48.8566,"lon":2.3522,"fact":"The Eiffel Tower was built for the 1889 World's Fair in Paris."},
 {"question":"The Great Pyramid of Giza stands just outside which major Egyptian city?","city":"Cairo","country":"Egypt","lat":30.0444,"lon":31.2357,"fact":"The Giza pyramids are on the edge of the greater Cairo area."},
 {"question":"The ancient Colosseum, where Romans watched public spectacles, is in which Italian city?","city":"Rome","country":"Italy","lat":41.9028,"lon":12.4964,"fact":"The Colosseum is nearly 2,000 years old and is one of Rome's best-known landmarks."},
 {"question":"The Statue of Liberty stands on an island in the harbour of which US city?","city":"New York","country":"United States","lat":40.7128,"lon":-74.0060,"fact":"The Statue of Liberty stands on Liberty Island in New York Harbour."},
 {"question":"The giant statue of Christ the Redeemer looks out over which Brazilian city?","city":"Rio de Janeiro","country":"Brazil","lat":-22.9068,"lon":-43.1729,"fact":"Christ the Redeemer stands atop Corcovado Mountain above Rio de Janeiro."},
 {"question":"The famous sail-shaped Opera House sits beside the harbour in which Australian city?","city":"Sydney","country":"Australia","lat":-33.8688,"lon":151.2093,"fact":"The Sydney Opera House opened in 1973 beside Sydney Harbour."},
 {"question":"Shibuya Crossing, one of the world's busiest pedestrian crossings, is in which Japanese city?","city":"Tokyo","country":"Japan","lat":35.6762,"lon":139.6503,"fact":"Tokyo is Japan's capital and one of the world's largest urban areas."},
 {"question":"The Petronas Twin Towers are a famous landmark in which Malaysian city?","city":"Kuala Lumpur","country":"Malaysia","lat":3.1390,"lon":101.6869,"fact":"The Petronas Twin Towers are among Kuala Lumpur's best-known buildings."},
 {"question":"Big Ben and the Houses of Parliament are beside the River Thames in which UK city?","city":"London","country":"United Kingdom","lat":51.5072,"lon":-0.1276,"fact":"Big Ben is the nickname often used for the Great Bell inside the Elizabeth Tower in London."},
 {"question":"Table Mountain rises above which South African coastal city?","city":"Cape Town","country":"South Africa","lat":-33.9249,"lon":18.4241,"fact":"Table Mountain is a flat-topped mountain overlooking Cape Town."},
]

def distance_km(a,b,c,d):
    r=6371
    p1,p2=math.radians(a),math.radians(c)
    dp=math.radians(c-a); dl=math.radians(d-b)
    x=math.sin(dp/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    return 2*r*math.asin(math.sqrt(x))

def reset():
    for k in ["q","stops","score","attempts","feedback","feedback_type","last_click"]:
        st.session_state.pop(k,None)
    st.rerun()

if "level" not in st.session_state: st.session_state.level="Level 1 — Destinations shown"
if "q" not in st.session_state: st.session_state.q=0
if "stops" not in st.session_state: st.session_state.stops=[]
if "score" not in st.session_state: st.session_state.score=0
if "attempts" not in st.session_state: st.session_state.attempts=0
if "feedback" not in st.session_state: st.session_state.feedback=""
if "feedback_type" not in st.session_state: st.session_state.feedback_type="info"
if "last_click" not in st.session_state: st.session_state.last_click=None

st.markdown("""
<style>
.stApp{background:linear-gradient(180deg,#092957 0%,#174d7c 38%,#eef6ff 100%)}
.hero{background:linear-gradient(100deg,#08244d,#15528a);color:white;padding:18px 24px;border-radius:18px;border:1px solid #5da9e8}
.hero h1{color:white;margin:0}.hero p{color:#e8f4ff;margin:5px 0 0}
.qcard{background:white;color:#102b50;padding:18px 22px;border-radius:15px;border-left:8px solid #f5bf43;margin:14px 0}
.sleigh{background:#fff8e7;color:#182b48;padding:22px;border-radius:16px;text-align:center;border:2px solid #f5c65c;font-size:1.35rem}
</style>
""",unsafe_allow_html=True)

st.markdown('<div class="hero"><h1>🎅 Santa’s Christmas World Tour 🌍</h1><p>Answer 10 world-knowledge questions by clicking the correct city on the map. Every correct answer sends Santa to his next stop!</p></div>',unsafe_allow_html=True)

if st.session_state.q == 0 and not st.session_state.stops:
    if "level_selector" not in st.session_state:
        st.session_state.level_selector = st.session_state.level
    st.selectbox(
        "Choose a game level",
        ["Level 1 — Destinations shown", "Level 2 — No destination markers"],
        key="level_selector",
    )
    st.session_state.level = st.session_state.level_selector

if st.session_state.q == 0 and not st.session_state.stops:
    if st.session_state.level == "Level 1 — Destinations shown":
        st.info("How to play: read the clue, zoom in on the world map, then click near the city you think is correct. The blue dots show possible destinations.")
    else:
        st.info("Challenge level: read each clue, zoom in on the world map, and click near the city you think is correct. Destination cities are not marked.")

if st.session_state.q >= len(QUESTIONS):
    st.balloons()
    st.success("🎄 You did it! Santa has completed his Christmas world tour!")
    st.metric("Your score",f"{st.session_state.score} / 10")
    st.markdown('<div class="sleigh">🎅 🛷 🦌<br><b>Santa says: Merry Christmas!</b><br>Thanks for helping me travel around the world!</div>',unsafe_allow_html=True)
    if st.button("Play again",type="primary"): reset()
    st.stop()

idx=st.session_state.q
q=QUESTIONS[idx]
st.progress(len(st.session_state.stops)/10,text=f"Santa's journey: {len(st.session_state.stops)} of 10 stops")
st.markdown(f'<div class="qcard"><h3>Question {idx+1}: {q["question"]}</h3><p>Zoom in and click near the city you think is correct.</p></div>',unsafe_allow_html=True)

map_col, side_col=st.columns([3,1])
with map_col:
    world=folium.Map(location=[18,8],zoom_start=2,min_zoom=1,control_scale=True,tiles=None)
    folium.TileLayer(
        tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
        attr="Sources: Esri, HERE, Garmin, USGS, Intermap, INCREMENT P, NRCan, Esri Japan, METI, Esri China (Hong Kong), Esri Korea, Esri (Thailand), NGCC, © OpenStreetMap contributors, and the GIS User Community.",
        name="Esri World Street Map",
        max_zoom=19,
    ).add_to(world)
    if st.session_state.level == "Level 1 — Destinations shown":
        for city in QUESTIONS:
            folium.CircleMarker([city["lat"],city["lon"]],radius=5,color="#174c85",weight=2,fill=True,fill_color="#68b9ee",fill_opacity=.9,tooltip="Possible destination").add_to(world)
    if st.session_state.stops:
        route=[(x["lat"],x["lon"]) for x in st.session_state.stops]
        folium.PolyLine(route,color="#e6a323",weight=4,opacity=.9,dash_array="8, 8").add_to(world)
        for stop in st.session_state.stops:
            folium.Marker([stop["lat"],stop["lon"]],tooltip=f'{stop["city"]}, {stop["country"]}',icon=folium.DivIcon(html='<div style="font-size:22px">🎅</div>')).add_to(world)
        current=st.session_state.stops[-1]
        santa_pos=[current["lat"],current["lon"]]
        santa_tip=f'Santa is at {current["city"]}'
    else:
        santa_pos=[82,0]; santa_tip="Santa is waiting at the North Pole"
    folium.Marker(santa_pos,tooltip=santa_tip,icon=folium.DivIcon(html='<div style="font-size:34px">🛷🎅</div>',icon_size=(75,38))).add_to(world)
    event=st_folium(world,height=570,use_container_width=True,key=f"map_{idx}",returned_objects=["last_clicked"])
    clicked=event.get("last_clicked") if event else None
    if clicked:
        click_key=(round(float(clicked["lat"]),5),round(float(clicked["lng"]),5),idx)
        if click_key != st.session_state.last_click:
            st.session_state.last_click=click_key
            st.session_state.attempts+=1
            nearest=min(QUESTIONS,key=lambda city:distance_km(float(clicked["lat"]),float(clicked["lng"]),city["lat"],city["lon"]))
            dist=distance_km(float(clicked["lat"]),float(clicked["lng"]),nearest["lat"],nearest["lon"])
            if nearest["city"]==q["city"] and dist<=350:
                st.session_state.stops.append({"city":q["city"],"country":q["country"],"lat":q["lat"],"lon":q["lon"]})
                st.session_state.score+=1
                st.session_state.feedback=f'🎉 Correct! Santa has arrived in {q["city"]}, {q["country"]}. {q["fact"]}'
                st.session_state.feedback_type="success"
                st.session_state.q+=1
                st.session_state.last_click=None
                st.rerun()
            elif dist>350:
                st.session_state.feedback="That click is a long way from one of Santa's destination cities. Zoom in and try clicking closer to a blue dot."
                st.session_state.feedback_type="warning"
            else:
                st.session_state.feedback=f"Not quite! You clicked closest to {nearest['city']}. Have another look at the clue and try again."
                st.session_state.feedback_type="error"

with side_col:
    st.markdown('<div class="sleigh">🎅<br>🛷🦌<br><b>Santa is on his way!</b><br><small>Help him find all 10 stops.</small></div>',unsafe_allow_html=True)
    st.markdown("### 🎁 Santa's stops")
    if st.session_state.stops:
        for n,s in enumerate(st.session_state.stops,1): st.write(f'✅ {n}. {s["city"]}, {s["country"]}')
    else: st.write("Santa is waiting at the North Pole.")
    if st.session_state.level == "Level 1 — Destinations shown":
        st.caption("Use the + and − buttons to zoom. The blue dots mark possible destination cities.")
    else:
        st.caption("Use the + and − buttons to zoom. In this level, destination cities are not marked.")

if st.session_state.feedback:
    if st.session_state.feedback_type=="success": st.success(st.session_state.feedback)
    elif st.session_state.feedback_type=="warning": st.warning(st.session_state.feedback)
    else: st.error(st.session_state.feedback)

st.caption("For ages 10–14. This game records quiz clicks only; it does not track anyone's real-world location.")
