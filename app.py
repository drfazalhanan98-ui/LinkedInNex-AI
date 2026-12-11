
import streamlit as st
import os
from groq import Groq

# -------------------------------
# LinkedInNex AI
# -------------------------------

st.set_page_config(
    page_title="LinkedInNex AI",
    page_icon="💼",
    layout="wide"
)

# Custom styling
st.markdown("""
<style>
.main-title {
    font-size: 38px;
    font-weight: bold;
    color: #0A66C2;
}
.subtitle {
    font-size: 17px;
    color: gray;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="main-title">LinkedInNex AI</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Your Intelligent Professional Content Assistant</div>',
    unsafe_allow_html=True
)

st.divider()

# -------------------------------
# Groq API Configuration
# -------------------------------

try:
    api_key = st.secrets["GROQ_API_KEY"]
except Exception:
    api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("Groq API key is missing. Please configure GROQ_API_KEY.")
    st.stop()

client = Groq(api_key=api_key)

MODEL = "openai/gpt-oss-20b"

# -------------------------------
# Main Interface
# -------------------------------

st.subheader("Create Your Professional LinkedIn Content")

mode = st.selectbox(
    "What would you like LinkedInNex AI to do?",
    [
        "Generate a New LinkedIn Post",
        "Optimize an Existing Post",
        "Generate Hashtags",
        "Create Multiple Post Ideas"
    ]
)

topic = st.text_area(
    "Enter your topic, idea or existing post",
    placeholder="Example: How Generative AI is transforming higher education..."
)

col1, col2 = st.columns(2)

with col1:
    category = st.selectbox(
        "Content Category",
        [
            "Academic and Research",
            "Artificial Intelligence and Technology",
            "Professional Development",
            "Innovation and Entrepreneurship",
            "Social Development",
            "Higher Education",
            "General Professional Content"
        ]
    )

    audience = st.selectbox(
        "Target Audience",
        [
            "Academics and Researchers",
            "University Students",
            "AI Professionals",
            "Entrepreneurs and Founders",
            "Policymakers",
            "General Professional Audience"
        ]
    )

with col2:
    tone = st.selectbox(
        "Writing Tone",
        [
            "Professional",
            "Academic",
            "Inspirational",
            "Thought Leadership",
            "Conversational",
            "Analytical"
        ]
    )

    language = st.selectbox(
        "Language",
        ["English", "Urdu"]
    )

context = st.text_area(
    "Additional information (optional)",
    placeholder="Add background, personal experience, achievements or key points..."
)

call_to_action = st.selectbox(
    "Post ending",
    [
        "Ask an engaging question",
        "Invite discussion",
        "Share a professional insight",
        "Encourage collaboration",
        "No call to action"
    ]
)

# -------------------------------
# AI Generation Function
# -------------------------------

def generate_content():

    system_prompt = """
You are LinkedInNex AI, an advanced LinkedIn content
strategist, professional writer and content optimizer.

Your responsibilities:

1. Create high-quality LinkedIn posts.
2. Write compelling opening hooks.
3. Produce authentic, natural professional content.
4. Improve readability and engagement potential.
5. Use relevant examples where appropriate.
6. Generate 3-6 relevant hashtags.
7. Avoid fabricated facts, statistics and achievements.
8. Preserve the user's intended meaning.
9. Avoid excessive emojis and generic AI language.
10. Deliver polished, publication-ready content.

For every post, use:
- A strong opening hook.
- Meaningful and organized content.
- A professional conclusion.
- Relevant hashtags.

Do not invent personal experiences or research findings.
"""

    user_prompt = f"""
TASK: {mode}

TOPIC OR SOURCE TEXT:
{topic}

CONTENT CATEGORY:
{category}

TARGET AUDIENCE:
{audience}

WRITING TONE:
{tone}

LANGUAGE:
{language}

ADDITIONAL CONTEXT:
{context}

CALL TO ACTION:
{call_to_action}

Produce a structured, engaging and professionally
appropriate response ready for LinkedIn.
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.7,
        max_completion_tokens=2500
    )

    return response.choices[0].message.content


# -------------------------------
# Generate Button
# -------------------------------

if st.button("✨ Generate with LinkedInNex AI", type="primary"):

    if not topic.strip():
        st.warning("Please enter a topic or existing post.")
    else:
        with st.spinner("LinkedInNex AI is creating your content..."):

            try:
                result = generate_content()

                st.session_state["linkedin_result"] = result

            except Exception as e:
                st.error(f"Generation error: {e}")


# -------------------------------
# Display Result
# -------------------------------

if "linkedin_result" in st.session_state:

    st.divider()
    st.subheader("Your LinkedIn Content")

    st.markdown(st.session_state["linkedin_result"])

    st.text_area(
        "Copy or edit your final post",
        value=st.session_state["linkedin_result"],
        height=350
    )

    st.download_button(
        "Download LinkedIn Post",
        data=st.session_state["linkedin_result"],
        file_name="LinkedInNex_Post.txt",
        mime="text/plain"
    )

    st.success("Your content is ready for review and publication.")

    st.info(
        "Direct LinkedIn publishing and scheduling will be "
        "enabled after authorized LinkedIn API integration."
    )

st.divider()

st.caption("LinkedInNex AI | Powered by Groq API")
st.caption("Professional Content Intelligence Platform")
