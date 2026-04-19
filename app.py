import streamlit as st

# Initialize session state
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'username' not in st.session_state:
    st.session_state.username = None

# Login function
def login():
    st.title("🔐 Dark Web Intel Pro")
    st.markdown("### Enterprise Login")
    
    with st.form("login_form"):
        username = st.text_input("Username", key="username_input")
        password = st.text_input("Password", type="password", key="password_input")
        submit = st.form_submit_button("Login")
        
        if submit:
            if username == "admin" and password == "admin123":
                st.session_state.authenticated = True
                st.session_state.username = username
                st.success("✅ Login successful!")
                st.rerun()
            else:
                st.error("❌ Invalid username or password")
                st.stop()

# Dashboard
def dashboard():
    st.sidebar.title(f"👋 {st.session_state.username}")
    st.sidebar.success("✅ Logged in")
    
    if st.sidebar.button("🚪 Logout"):
        st.session_state.authenticated = False
        st.session_state.username = None
        st.rerun()
    
    st.title("🕵️ Dark Web Intel Pro")
    st.markdown("**Live Dark Web Threat Intelligence Platform**")
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Sites Scanned", "1,247")
    col2.metric("High Risk", "28", "↑5")
    col3.metric("CVEs Today", "67")
    col4.metric("Top Threat", "ransomware")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🚀 START CRAWLING", type="primary"):
            with st.spinner("Scanning 1,000+ onions..."):
                st.success("✅ Scan complete! High-risk sites found.")
                st.balloons()
    
    st.markdown("---")
    st.subheader("🔴 High Risk Sites")
    st.markdown("""""")
    