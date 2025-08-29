import streamlit as st
import json
import os

# Set your admin password here
ADMIN_PASSWORD = "Onyifrosh5#"

# File paths
SETUPS_FILE = "setups.json"
IMAGES_DIR = "images"

# Ensure setups file and image folder exist
if not os.path.exists(SETUPS_FILE):
    with open(SETUPS_FILE, "w") as f:
        json.dump([], f)

if not os.path.exists(IMAGES_DIR):
    os.makedirs(IMAGES_DIR)

# Load setups
def load_setups():
    with open(SETUPS_FILE, "r") as f:
        return json.load(f)

# Save setups
def save_setups(setups):
    with open(SETUPS_FILE, "w") as f:
        json.dump(setups, f, indent=4)

# Viewer page
def show_setups():
    st.title("📊 Chart Setup Viewer")
    setups = load_setups()

    if not setups:
        st.info("No setups posted yet.")
        return

    for setup in setups:
        st.image(setup["image"], width=400)
        st.write(f"**Entry Type:** {setup['entry_type']}")
        st.write(f"**Entry Price:** {setup['entry_price']}")
        st.write(f"**Stop Loss:** {setup['stop_loss']}")
        st.write(f"**Take Profit:** {setup['take_profit']}")
        st.markdown("---")

# Admin page
def admin_panel():
    st.title("🔐 Admin Dashboard")

    # Password protection
    password = st.text_input("Enter admin password", type="password")
    if password != ADMIN_PASSWORD:
        st.warning("Access denied. Enter correct password to continue.")
        return

    setups = load_setups()

    st.subheader("📥 Post New Setup")
    uploaded_file = st.file_uploader("Upload Chart Image", type=["png", "jpg", "jpeg"])
    entry_type = st.selectbox("Entry Type", ["Buy Limit", "Sell Limit"])
    entry_price = st.text_input("Entry Price")
    stop_loss = st.text_input("Stop Loss")
    take_profit = st.text_input("Take Profit")

    if st.button("Post Setup"):
        if uploaded_file:
            image_path = os.path.join(IMAGES_DIR, uploaded_file.name)
            with open(image_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

            new_setup = {
                "image": image_path,
                "entry_type": entry_type,
                "entry_price": entry_price,
                "stop_loss": stop_loss,
                "take_profit": take_profit
            }

            setups.append(new_setup)
            save_setups(setups)
            st.success("Setup posted successfully!")
        else:
            st.error("Please upload an image.")

    st.subheader("🗑️ Delete Setup")
    if setups:
        setup_to_delete = st.selectbox("Select Setup to Delete", [s["image"] for s in setups])
        if st.button("Delete Selected Setup"):
            setups = [s for s in setups if s["image"] != setup_to_delete]
            save_setups(setups)
            st.success("Setup deleted.")
    else:
        st.info("No setups to delete.")

# Sidebar navigation
st.sidebar.title("📁 Navigation")
page = st.sidebar.radio("Go to", ["View Setups", "Admin Dashboard"])

if page == "View Setups":
    show_setups()
elif page == "Admin Dashboard":
    admin_panel()
