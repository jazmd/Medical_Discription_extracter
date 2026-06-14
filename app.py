from dotenv import load_dotenv
load_dotenv()

import os
import streamlit as st
from PIL import Image
import google.generativeai as genai
import anthropic

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

_CLAUDE_SYSTEM = """You are a medical document analysis expert. Generate a precise, structured \
extraction prompt for an AI vision model analyzing a medical document.

The prompt should:
- Target the specific information relevant to the user's question
- Request clearly organized output with appropriate sections
- Include clinical terminology where relevant
- Be comprehensive but focused on the user's goal

Return only the extraction prompt text, nothing else."""

_DEFAULT_PROMPT = """Analyze this medical document and provide a structured summary covering:

1. **Patient Information** (if visible): name, age, date
2. **Primary Diagnosis / Condition**: main medical findings
3. **Key Clinical Findings**: test results, observations, measurements
4. **Medications / Treatments**: prescribed drugs, dosages, treatment plans
5. **Doctor's Recommendations**: follow-up actions, lifestyle advice
6. **Additional Notes**: any other clinically relevant information

Use plain language where possible and flag anything requiring urgent attention."""


def claude_generate_prompt(user_question: str) -> str:
    """Step 1 — Claude generates a structured medical extraction prompt."""
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        return _DEFAULT_PROMPT

    client = anthropic.Anthropic(api_key=api_key)
    goal = user_question.strip() or "Provide a comprehensive medical document analysis"

    message = client.messages.create(
        model="claude-opus-4-8",
        max_tokens=2048,
        thinking={"type": "adaptive"},
        system=_CLAUDE_SYSTEM,
        messages=[{
            "role": "user",
            "content": f"Generate a medical extraction prompt for: {goal}",
        }],
    )
    return next(
        (block.text for block in message.content if block.type == "text"),
        _DEFAULT_PROMPT,
    )


def gemini_analyze_document(image: Image.Image, extraction_prompt: str) -> str:
    """Step 2 — Gemini (NotebookLM-style) synthesizes answers from the document."""
    model = genai.GenerativeModel("gemini-1.5-pro-latest")
    context = (
        "You are analyzing a medical document image. "
        "Extract and synthesize the information accurately and completely. "
        "Organize your response clearly with appropriate section headings."
    )
    response = model.generate_content([f"{context}\n\n{extraction_prompt}", image])
    return response.text


# ── UI ───────────────────────────────────────────────────────────────────────
st.set_page_config(page_title="Medical Description Analyzer", layout="wide")
st.title("💡 Medical Descriptions Extracter 📄")
st.caption(
    "Claude generates structured extraction prompts → "
    "Gemini synthesizes answers from your medical document"
)

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Upload Document")
    uploaded_file = st.file_uploader(
        "Choose a medical image...", type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Document", use_container_width=True)

    user_question = st.text_area(
        "What would you like to know?",
        placeholder=(
            "E.g., 'What is the diagnosis?' or "
            "'What medications are prescribed?'"
        ),
        height=100,
        key="user_question",
    )

    submit = st.button("Analyze Document", type="primary", use_container_width=True)

with col2:
    st.subheader("Analysis Results")

    if submit:
        if uploaded_file is None:
            st.warning("Please upload a medical document first.")
        else:
            try:
                with st.spinner("Claude is generating extraction prompts…"):
                    extraction_prompt = claude_generate_prompt(user_question)

                with st.expander("Claude's Extraction Prompt", expanded=False):
                    st.markdown(extraction_prompt)

                with st.spinner("Gemini is synthesizing the medical analysis…"):
                    analysis = gemini_analyze_document(image, extraction_prompt)

                st.markdown("### Medical Analysis")
                st.markdown(analysis)

                st.download_button(
                    "Download Analysis",
                    analysis,
                    file_name="medical_analysis.txt",
                    mime="text/plain",
                    use_container_width=True,
                )

            except anthropic.AuthenticationError:
                st.error(
                    "Anthropic API key is invalid or missing. "
                    "Please set the ANTHROPIC_API_KEY environment variable."
                )
            except anthropic.APIError as exc:
                st.error(f"Claude API error: {exc}")
            except Exception as exc:
                st.error(f"Analysis failed: {exc}")
