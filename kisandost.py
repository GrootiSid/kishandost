import streamlit as st
import time
from PIL import Image

# --- Page Configuration ---
st.set_page_config(
    page_title="Krishi Mitra AI",
    page_icon="🧑‍🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Simulated User Database ---
# In a real app, this would be a secure database.
USER_DATA = {
    "farmer1@email.com": {
        "password": "123",
        "first_name": "Ramesh",
        "last_name": "Kumar",
        "address": "Village Rampur, District Sonipat, Haryana",
        "land_area": "5 Acres",
        "current_crop": "Wheat (Rabi)"
    },
    "9876543210": {
        "password": "456",
        "first_name": "Sita",
        "last_name": "Devi",
        "address": "Village Madhopur, District Pune, Maharashtra",
        "land_area": "10 Acres",
        "current_crop": "Sugarcane"
    }
}


# --- Simulated AI Model ---
def analyze_crop_image(image_file):
    """
    Simulates an AI model analyzing a crop image.
    In a real application, this function would call a trained machine learning model
    (e.g., a TensorFlow/PyTorch CNN model) to detect diseases.
    """
    with st.spinner('Krishi Mitra AI is analyzing the image... 🔍'):
        time.sleep(3)  # Simulate processing time

    # Simulate different results based on filename for demonstration
    filename = image_file.name.lower()
    if "healthy" in filename:
        return {
            "disease": "Healthy",
            "confidence": "98%",
            "recommendation": "The crop appears to be healthy. Continue with regular monitoring and good agricultural practices.",
            "first_aid": "No immediate action required. Ensure proper irrigation and nutrient management."
        }
    elif "blight" in filename:
        return {
            "disease": "Late Blight",
            "confidence": "92%",
            "recommendation": "Isolate the affected plants. Apply a recommended fungicide (e.g., Mancozeb, Chlorothalonil). Avoid overhead irrigation to reduce leaf wetness.",
            "first_aid": "Immediately remove and destroy infected leaves. Increase air circulation around the plants."
        }
    elif "rust" in filename:
        return {
            "disease": "Rust",
            "confidence": "95%",
            "recommendation": "Apply a sulfur-based or copper-based fungicide. Plant rust-resistant varieties in the next season. Remove and destroy infected plant debris after harvest.",
            "first_aid": "Avoid working in the fields when plants are wet. Dust with sulfur powder as an immediate measure."
        }
    else:
        return {
            "disease": "Could not determine (or Healthy)",
            "confidence": "60%",
            "recommendation": "The analysis is inconclusive. Please ensure the image is clear and shows the affected area properly. If symptoms persist, consult a local agricultural expert.",
            "first_aid": "Monitor the plant closely for any developing symptoms. Ensure it has adequate water and sunlight."
        }


# --- UI Functions for Dashboard Pages ---

def show_profile(user_info):
    st.title(f"🧑‍🌾 Welcome, {user_info['first_name']}!")
    st.subheader("Farmer Profile")

    col1, col2 = st.columns(2)
    with col1:
        st.info(f"**Name:** {user_info['first_name']} {user_info['last_name']}")
        st.info(f"**Address:** {user_info['address']}")
    with col2:
        st.success(f"**Total Land Area:** {user_info['land_area']}")
        st.warning(f"**Current Planted Crop:** {user_info['current_crop']}")

    st.markdown("---")
    st.subheader("Pre-Guidance for Your Current Crop")
    if "wheat" in user_info['current_crop'].lower():
        st.markdown("""
        *   **Sowing:** Ensure timely sowing (usually November) for best yield.
        *   **Irrigation:** Critical irrigation stages are at Crown Root Initiation (CRI), Tillering, and Flowering.
        *   **Fertilizer:** Apply a balanced dose of NPK fertilizers as per soil test results.
        *   **Weed Control:** Use a recommended herbicide around 30-35 days after sowing.
        """)
    elif "sugarcane" in user_info['current_crop'].lower():
        st.markdown("""
        *   **Planting:** Use healthy setts treated with fungicide.
        *   **Irrigation:** Sugarcane is a water-intensive crop. Ensure consistent moisture, especially during the formation phase.
        *   **Fertilizer:** Requires heavy nitrogen application. Split the dose for better efficiency.
        *   **Pest Control:** Be vigilant for pests like early shoot borer and pyrilla.
        """)
    else:
        st.write("No specific guidance available for the current crop. Please check the Knowledge Base.")


def show_crop_doctor():
    st.title("🌿 AI Crop Disease Inspector")
    st.write("Upload a clear image of the affected crop leaf for an AI-powered diagnosis.")

    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

    if uploaded_file is not None:
        st.image(uploaded_file, caption='Uploaded Image.', use_column_width=True, width=300)

        if st.button('Analyze Crop'):
            result = analyze_crop_image(uploaded_file)

            st.subheader("🔬 Analysis Result")
            st.success(f"**Detected Disease:** {result['disease']} (Confidence: {result['confidence']})")

            st.subheader("✅ Recommended Action")
            st.write(result['recommendation'])

            st.subheader("🩹 First-Aid / Immediate Steps")
            st.warning(result['first_aid'])


def show_seasonal_guide():
    st.title("📅 Seasonal Crop Guide")
    st.write("Get recommendations for crops based on Indian planting seasons.")

    tab1, tab2, tab3 = st.tabs(["Kharif (Monsoon Crops)", "Rabi (Winter Crops)", "Zaid (Summer Crops)"])

    with tab1:
        st.header("Kharif Crops (June to October)")
        st.markdown("""
        *   **Rice:** Requires significant rainfall and high humidity.
        *   **Maize (Corn):** Versatile crop grown in various soil types.
        *   **Soybean:** Major oilseed crop, needs well-drained loamy soil.
        *   **Cotton:** Requires a long, frost-free period and high temperatures.
        *   **Sugarcane:** Can be a Kharif or annual crop.
        """)

    with tab2:
        st.header("Rabi Crops (November to April)")
        st.markdown("""
        *   **Wheat:** The primary Rabi crop, requires cool climate for growth and warm climate for ripening.
        *   **Barley:** Tolerant to drought and saline conditions.
        *   **Mustard:** Major oilseed crop for the Rabi season.
        *   **Gram (Chickpea):** Important pulse crop, thrives in cooler, drier climates.
        *   **Peas:** Grown for both vegetable and pulse purposes.
        """)

    with tab3:
        st.header("Zaid Crops (March to June)")
        st.markdown("""
        *   **Watermelon:** Requires high temperatures and sandy soil.
        *   **Muskmelon:** Similar requirements to watermelon.
        *   **Cucumber:** A fast-growing vine crop.
        *   **Moong Dal (Green Gram):** A short-duration pulse crop that fits well between Rabi and Kharif.
        """)


def show_knowledge_base():
    st.title("📚 Farming Information Hub")

    st.subheader("Soil Health")
    st.write(
        "Healthy soil is the foundation of good farming. Regularly test your soil's pH and nutrient levels. Use organic manure and compost to improve soil structure and fertility. Practice crop rotation to prevent nutrient depletion.")

    st.subheader("Irrigation Techniques")
    st.write(
        "**Drip Irrigation:** Most efficient method, delivering water directly to the plant roots, reducing water waste. Ideal for row crops and orchards. \n\n**Sprinkler Irrigation:** Simulates rainfall, suitable for sandy soils and uneven terrain. \n\n**Flood Irrigation:** Traditional method, but can lead to significant water loss and soil erosion.")

    st.subheader("Integrated Pest Management (IPM)")
    st.write(
        "IPM is a sustainable approach to managing pests. It involves using a combination of techniques: \n1. **Biological Control:** Using natural predators. \n2. **Cultural Control:** Crop rotation, trap crops. \n3. **Physical/Mechanical Control:** Hand-picking pests, using traps. \n4. **Chemical Control:** Using pesticides judiciously and only when necessary.")


# --- Main Application Flow ---

# Initialize session state for login
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False
    st.session_state['username'] = None

# --- Login Page ---
if not st.session_state['logged_in']:
    st.title("Welcome to Krishi Mitra AI 🤖")
    st.header("Farmer Login")

    username = st.text_input("Enter Email or Mobile Number")
    password = st.text_input("Enter Password", type="password")

    col1, col2, col3 = st.columns([1, 1, 2])
    with col1:
        if st.button("Login"):
            if username in USER_DATA and USER_DATA[username]['password'] == password:
                st.session_state['logged_in'] = True
                st.session_state['username'] = username
                st.rerun()  # Rerun the script to show the dashboard
            else:
                st.error("Invalid username or password.")
    with col2:
        # This is a placeholder to show the UI. Real DigiLocker integration is complex.
        if st.button("Login with DigiLocker", disabled=True):
            st.info("DigiLocker integration coming soon!")

    st.info("Use `farmer1@email.com` / `123` or `9876543210` / `456` to log in.")


# --- Dashboard Page ---
else:
    user_info = USER_DATA[st.session_state['username']]

    st.sidebar.title("Dashboard Menu")
    st.sidebar.write(f"Logged in as: **{user_info['first_name']}**")
    st.sidebar.markdown("---")

    page = st.sidebar.radio(
        "Navigate",
        ["Profile", "AI Crop Inspector", "Seasonal Guide", "Information Hub"]
    )

    st.sidebar.markdown("---")
    if st.sidebar.button("Logout"):
        st.session_state['logged_in'] = False
        st.session_state['username'] = None
        st.rerun()

    # Display the selected page
    if page == "Profile":
        show_profile(user_info)
    elif page == "AI Crop Inspector":
        show_crop_doctor()
    elif page == "Seasonal Guide":
        show_seasonal_guide()
    elif page == "Information Hub":
        show_knowledge_base()