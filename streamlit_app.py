import streamlit as st
from zoneinfo import ZoneInfo
from datetime import datetime

timezone=ZoneInfo("America/New_York")

st.title("Greeting App")
now=datetime.now(timezone)
hour=now.hour
day=now.strftime("%A")
if hour < 12:
    greeting="Good Morning"
elif hour < 18:
    greeting="Good Afternoon"
else:
    greeting="Good Evening"

st.title(f"{greeting}")
st.subheader(f"its {day}")

print(greeting)
print(now)
print(hour)
print(day)