import streamlit as st
import time

# Page Configuration
st.set_page_config(
    page_title="McDonald's NZ | Consumer Rewards",
    page_icon="🍔",
    layout="centered"
)

# Your MaxBounty Tracking Link
TRACKING_URL = "https://afflat3c1.com/trk/lnk/4358B6EB-3BBD-4AB8-9F6E-71E875E1636C/?o=13453&c=918277&a=788775&k=F66B9F23C45BA8FDD87A867936DA86A8&l=14042"

# Professional CSS for a clean restaurant vibe
st.markdown("""
    <style>
    .stApp { background-color: #fcfcfc; }
    .stButton>button {
        width: 100%;
        background-color: #DA291C;
        color: #FFC72C;
        font-weight: bold;
        font-size: 22px;
        border: 2px solid #FFC72C;
        border-radius: 10px;
        height: 3.5em;
    }
    .stButton>button:hover {
        background-color: #FFC72C;
        color: #DA291C;
    }
    h1 { color: #DA291C; font-family: 'Arial Black'; text-align: center; }
    h3 { text-align: center; color: #444; }
    </style>
    """, unsafe_allow_html=True)

# Main Content
st.markdown("<h1>🍔 McDonald's New Zealand</h1>", unsafe_allow_html=True)
st.markdown("<h3>Official 2026 Rewards Distribution</h3>", unsafe_allow_html=True)
st.write("---")

# Eligibility Box
st.markdown("""
    <div style='background-color: #e8f4fd; padding: 15px; border-radius: 10px; border-left: 5px solid #007bff; margin-bottom: 20px; color: #004085;'>
        <strong>📍 System Notice:</strong> Digital voucher allocation is currently active for <b>New Zealand</b> residents.
    </div>
    """, unsafe_allow_html=True)

# Age Verification
st.subheader("Verify Your Eligibility")
age = st.number_input("Enter Your Current Age:", min_value=10, max_value=100, value=30)

st.info("Note: Per distribution terms, priority is given to residents aged 30 and over.")

if st.button("Check Voucher Availability"):
    if age < 30:
        st.error("Sorry, this specific rewards program is reserved for residents aged 30 and above.")
    else:
        with st.status("Connecting to NZ Distribution Servers...", expanded=True) as status:
            time.sleep(1)
            st.write("📡 Encrypting connection... Secure.")
            time.sleep(1)
            st.write("📍 Checking Regional Stock for New Zealand...")
            time.sleep(1.5)
            status.update(label="Validation Successful!", state="complete", expanded=False)
        
        st.balloons()
        st.success("🎉 Congratulations! (1) McDonald's Digital Voucher has been reserved for you.")
        
        st.markdown("### Final Step Required:")
        st.write("To claim your voucher, please complete the secure verification form on the next page.")

        # Final CTA Button
        st.markdown(f"""
            <a href="{TRACKING_URL}" target="_blank" style="text-decoration: none;">
                <div style="background-color: #28a745; color: white; padding: 20px; text-align: center; border-radius: 10px; font-weight: bold; font-size: 24px; box-shadow: 0 4px 8px rgba(0,0,0,0.2);">
                    CLAIM MY VOUCHER NOW 📥
                </div>
            </a>
            <p style='text-align: center; font-size: 12px; color: gray; margin-top: 10px;'>
                (Safe & Secure | Single Page Entry Only)
            </p>
            """, unsafe_allow_html=True)

# Footer
st.write("---")
st.caption("© 2026 Consumer Insights NZ | Independent Promotion")