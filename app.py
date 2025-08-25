import streamlit as st

st.set_page_config(page_title="EduTech App", layout="wide")

# Sidebar Navigation
menu = ["Home", "Training Classes", "Projects", "Resume Builder", "Aptitude Classes", "Progress Tracker"]
choice = st.sidebar.selectbox("Navigate", menu)

# Styling
st.markdown("""
<style>
    .main { background-color: white; }
    .stButton>button {
        background-color: #007BFF;
        color: white;
    }
    .stTextInput>div>div>input {
        background-color: white;
        color: black;
    }
</style>
""", unsafe_allow_html=True)

# Pages
if choice == "Home":
    st.title("💙 Welcome to the EduTech App")
    st.write("Choose a section from the sidebar to begin.")

elif choice == "Training Classes":
    st.header("📚 Training Classes")
    st.video("https://sample-videos.com/video123/mp4/720/big_buck_bunny_720p_1mb.mp4")

    if st.button("Mark as Complete"):
        st.success("🎉 Hurray! You completed the training.")

elif choice == "Projects":
    st.header("🧪 Projects")
    st.markdown("""
- Project 1: Build a calculator
- Project 2: Create a personal portfolio
- Project 3: Design a to-do list app
""")

elif choice == "Resume Builder":
    st.header("📄 Resume Builder")

    name = st.text_input("Full Name")
    email = st.text_input("Email")
    skills = st.text_area("Skills")
    education = st.text_area("Education")
    experience = st.text_area("Experience")

    if st.button("Generate Resume"):
        resume = f"""
Name: {name}
Email: {email}

Skills:
{skills}

Education:
{education}

Experience:
{experience}
"""
        st.download_button("📄 Download Resume", resume, file_name="resume.txt")

elif choice == "Aptitude Classes":
    st.header("🧠 Aptitude Classes")
    st.write("Coming soon: Logic puzzles, reasoning and math problems!")

elif choice == "Progress Tracker":
    st.header("📊 Progress Tracker")
    st.write("Track your progress below:")
    st.progress(80)
    st.write("✅ Training Completed")
    st.write("✅ Resume Submitted")
    st.write("❌ Aptitude Not Started")
