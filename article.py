import streamlit as st
import requests
import json
import time

# Page configuration
st.set_page_config(
    page_title="AI Article Generator",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for dark theme and styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #ffffff;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #cccccc;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #ffffff;
        margin-bottom: 1rem;
        margin-top: 2rem;
    }
    .stSelectbox > div > div {
        background-color: #2b2b2b;
    }
    .stTextInput > div > div {
        background-color: #2b2b2b;
    }
    .success-message {
        background-color: #1e7e34;
        color: white;
        padding: 0.75rem;
        border-radius: 0.375rem;
        margin: 1rem 0;
    }
    .generated-article {
        background-color: #1e1e1e;
        padding: 1.5rem;
        border-radius: 0.5rem;
        margin-top: 1rem;
        border: 1px solid #404040;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar Configuration
with st.sidebar:
    st.markdown("### ⚙️ Configuration")
    
    webhook_url = st.text_input(
        "n8n Webhook URL",
        value="http://localhost:5678/webhook/article-generator",
        help="Enter your n8n webhook URL"
    )
    
    request_timeout = st.slider(
        "Request Timeout (seconds)",
        min_value=10,
        max_value=300,
        value=60,
        help="Timeout for the webhook request"
    )

# Main content
st.markdown('<div class="main-header">📝 AI Article Generator</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Enter your topic and let AI research and generate a comprehensive article for you!</div>', unsafe_allow_html=True)

# Article Details Section
st.markdown('<div class="section-header">🎯 Article Details</div>', unsafe_allow_html=True)

# Topic input
topic = st.text_input(
    "What topic would you like an article about?",
    value="Jet Rockets",
    placeholder="Enter your article topic here..."
)

# Layout for dropdowns
col1, col2 = st.columns(2)

with col1:
    article_length = st.selectbox(
        "Article Length",
        options=[
            "Short (300-500 words)",
            "Medium (800-1200 words)",
            "Long (1500-2500 words)",
            "Very Long (3000+ words)"
        ],
        index=1  # Default to Medium
    )

with col2:
    writing_style = st.selectbox(
        "Writing Style",
        options=[
            "Professional",
            "Casual",
            "Academic",
            "Technical",
            "Creative",
            "Journalistic"
        ],
        index=0  # Default to Professional
    )

# Target Audience
target_audience = st.selectbox(
    "Target Audience",
    options=[
        "General Public",
        "Students",
        "Professionals",
        "Experts",
        "Children",
        "Teenagers"
    ],
    index=0  # Default to General Public
)

# Generate Article Button
st.markdown("<br>", unsafe_allow_html=True)
if st.button("📝 Generate Article", type="primary", use_container_width=True):
    if not topic.strip():
        st.error("Please enter a topic for the article.")
    elif not webhook_url.strip():
        st.error("Please enter a valid webhook URL in the sidebar.")
    else:
        # Prepare the payload
        payload = {
            "topic": topic.strip(),
            "article_length": article_length,
            "writing_style": writing_style,
            "target_audience": target_audience,
            "timestamp": time.time()
        }
        
        # Show loading spinner
        with st.spinner("Generating your article... This may take a few minutes."):
            try:
                # Send request to n8n webhook
                response = requests.post(
                    webhook_url,
                    json=payload,
                    timeout=request_timeout,
                    headers={"Content-Type": "application/json"}
                )
                
                if response.status_code == 200:
                    # Success message
                    st.markdown('<div class="success-message">✅ Article generated successfully!</div>', unsafe_allow_html=True)
                    
                    # Display the generated article
                    st.markdown('<div class="section-header">📄 Generated Article</div>', unsafe_allow_html=True)
                    
                    try:
                        # Try to parse JSON response
                        result = response.json()
                        
                        # Display article content
                        if isinstance(result, dict):
                            if "article" in result:
                                st.markdown(result["article"])
                            elif "content" in result:
                                st.markdown(result["content"])
                            else:
                                st.markdown(json.dumps(result, indent=2))
                        elif result is not None:
                            st.markdown(str(result))
                        else:
                            st.markdown(response.text)
                            
                    except json.JSONDecodeError:
                        # If response is not JSON, display as text
                        st.markdown(f'<div class="generated-article">{response.text}</div>', unsafe_allow_html=True)
                    
                    # Show raw response in expander for debugging
                    with st.expander("🔍 View Raw Response"):
                        st.json(response.json() if response.headers.get('content-type') == 'application/json' else response.text)
                
                else:
                    st.error(f"Failed to generate article. HTTP {response.status_code}: {response.text}")
                    
            except requests.exceptions.Timeout:
                st.error("Request timed out. Please try again or increase the timeout in the sidebar.")
            except requests.exceptions.ConnectionError:
                st.error("Failed to connect to the webhook URL. Please check the URL and your network connection.")

# Footer information
st.markdown("<br><br>", unsafe_allow_html=True)
with st.expander("ℹ️ How to use"):
    st.markdown("""
    1. **Configure the webhook**: Enter your n8n webhook URL in the sidebar
    2. **Enter your topic**: Describe what you want the article to be about
    3. **Select preferences**: Choose article length, writing style, and target audience
    4. **Generate**: Click the generate button and wait for your article
    
    **Note**: Make sure your n8n workflow is running and accessible at the provided webhook URL.
    """)

# Display current settings
with st.expander("📋 Current Settings"):
    st.json({
        "topic": topic,
        "article_length": article_length,
        "writing_style": writing_style,
        "target_audience": target_audience,
        "webhook_url": webhook_url,
        "timeout": request_timeout
    })