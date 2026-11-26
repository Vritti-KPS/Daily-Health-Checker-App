import streamlit as st

# Application title
st.title("Daily Health Checker")
st.write("Welcome! Check your daily health and lifestyle.")

# Collect user information
name = st.text_input("Enter your Name")

age = st.number_input("Enter your Age", min_value=1, max_value=100, step=1)

sleep = st.number_input("Hours of Sleep", min_value=0.0, max_value=24.0)

water = st.number_input("Glasses of Water Consumed", min_value=0, max_value=30)

exercise = st.number_input("Daily Exercise (in minutes)", min_value=0, max_value=300)

screen = st.number_input("Daily Screen Time (in hours)", min_value=0.0, max_value=24.0)

mood = st.selectbox(
    "How is your mood today?",
    ["Happy", "Sad", "Stressed", "Energetic"]
)

# Button to check health
if st.button("Check My Health"):

    if name == "":
        st.warning("Please enter your name.")

    else:
        st.subheader("Daily Health Summary")
        st.write("Hello,", name)
        st.write("Age:", age)

        # Sleep analysis
        if sleep >= 8:
            st.success("Great! You are getting enough sleep.")
        elif sleep >= 6:
            st.info("Try to get a little more sleep.")
        else:
            st.warning("You need more sleep. Take proper rest.")

        # Water analysis
        if water >= 8:
            st.success("Great! You are drinking enough water.")
        elif water >= 5:
            st.info("Try to drink a little more water.")
        else:
            st.warning("Drink more water to stay hydrated.")

        # Exercise analysis
        if exercise >= 30:
            st.success("Excellent! You are exercising regularly.")
        elif exercise > 0:
            st.info("Try to exercise for at least 30 minutes.")
        else:
            st.warning("Try to include exercise in your daily routine.")

        # Screen time analysis
        if screen <= 2:
            st.success("Good! Your screen time is under control.")
        elif screen <= 5:
            st.info("Try to reduce your screen time.")
        else:
            st.warning("Too much screen time! Take breaks.")

        # Mood analysis
        st.subheader("Your Mood Report")

        if mood == "Happy":
            st.success("Keep smiling! Stay happy.")
        elif mood == "Sad":
            st.info("Talk to someone you trust and do something you enjoy.")
        elif mood == "Stressed":
            st.warning("Take a break, relax and practise deep breathing.")
        else:
            st.success("Great energy! Keep up your positive attitude.")

        # Final message
        st.subheader("Final Health Message")
        st.write("Thank you", name, "for using Daily Health Checker!")
        st.write("Remember: Eat healthy, sleep well and stay active.")

# Reset Button
if st.button("Reset"):
    st.rerun()
