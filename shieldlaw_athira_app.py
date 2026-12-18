import streamlit as st
from io import BytesIO
from docx import Document
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from PIL import Image
import re

st.set_page_config(page_title="ShieldLaw v2", page_icon="🛡️", layout="wide")

st.markdown("""
<style>                                                                
:root { --navy: #14243a; --gold: #c6a15b; --ink: #243247; --muted: #6b7788; }
.stApp { background: linear-gradient(180deg, #f7f9fc 0%, #ffffff 42%); color: var(--ink); }
[data-testid="stSidebar"] { background: #14243a; }
[data-testid="stSidebar"] * { color: #f4f6fa !important; }
[data-testid="stSidebar"] [data-testid="stRadio"] label { padding: 7px 8px; border-radius: 9px; }
.block-container { padding-top: 2.3rem; padding-bottom: 2.5rem; max-width: 1150px; }
h1, h2, h3 { color: #14243a !important; }
.hero-card { background: linear-gradient(135deg, #14243a 0%, #243c59 100%); border: 1px solid #c6a15b; border-radius: 20px; padding: 30px 32px; margin: 12px 0 22px; color: #fff; box-shadow: 0 10px 28px rgba(20,36,58,.12); }
.hero-card h2 { color: #fff !important; margin: 0 0 8px 0; font-size: 2rem; }
.hero-card p { color: #e5ebf3; font-size: 1.05rem; margin: 0; }
.feature-card { background: #fff; border: 1px solid #e4e9f0; border-top: 4px solid #c6a15b; border-radius: 15px; padding: 20px 18px; min-height: 145px; box-shadow: 0 5px 18px rgba(20,36,58,.05); }
.feature-card h4 { color: #14243a; margin: 0 0 9px 0; }
.feature-card p { color: #6b7788; font-size: .95rem; margin: 0; }
.section-note { color: #6b7788; margin-top: -8px; }
.stButton > button, .stDownloadButton > button, [data-testid="stFormSubmitButton"] button { border-radius: 10px; border: 1px solid #c6a15b; background: #14243a; color: white; font-weight: 600; }
.stButton > button:hover, .stDownloadButton > button:hover, [data-testid="stFormSubmitButton"] button:hover { background: #243c59; color: white; border-color: #c6a15b; }
[data-testid="stMetric"] { background: #fff; border: 1px solid #e4e9f0; border-radius: 12px; padding: 12px 16px; }
</style>
""", unsafe_allow_html=True)

st.title("🛡️ ShieldLaw v2")
st.caption("Consumer rights support • Document templates • Secure document handling")
st.info("Student prototype for demonstration. Generated templates are examples and are not legal advice.")

page = st.sidebar.radio("Navigate", ["Home", "Generate a Rental Agreement", "Privacy Guard Demo"])

if page == "Home":
    st.markdown("""
    <div class="hero-card">
      <h2>Welcome to ShieldLaw</h2>
      <p>A simple student prototype for consumer-rights support, structured document drafts, and privacy-aware document handling.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Explore the prototype")
    st.markdown('<p class="section-note">Choose a module from the sidebar to try a demonstration.</p>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("""<div class="feature-card"><h4>📄 Document Templates</h4><p>Fill in guided details to create a sample rental agreement draft.</p></div>""", unsafe_allow_html=True)
    with c2:
        st.markdown("""<div class="feature-card"><h4>📝 Word & PDF Export</h4><p>Download the generated draft in convenient document formats.</p></div>""", unsafe_allow_html=True)
    with c3:
        st.markdown("""<div class="feature-card"><h4>🛡️ Privacy Guard</h4><p>Try the image re-encoding demonstration for metadata handling.</p></div>""", unsafe_allow_html=True)

    st.markdown("### Get started")
    st.write("Use **Generate a Rental Agreement** to create a sample draft, or open **Privacy Guard Demo** to upload a sample image and download its cleaned version.")
    st.warning("Student prototype for demonstration only. Generated templates are examples and are not legal advice.")

elif page == "Generate a Rental Agreement":
    st.header("Guided Document Generator")
    st.write("Enter sample details below. The app will create a downloadable draft template.")

    with st.form("rental_form"):
        landlord = st.text_input("Landlord name")
        tenant = st.text_input("Tenant name")
        address = st.text_area("Property address")
        rent = st.number_input("Monthly rent (₹)", min_value=0, step=500)
        duration = st.number_input("Agreement duration (months)", min_value=1, max_value=60, value=11)
        start_date = st.date_input("Agreement start date")
        submitted = st.form_submit_button("Generate document")

    if submitted:
        if not landlord.strip() or not tenant.strip() or not address.strip():
            st.error("Please fill in landlord name, tenant name, and property address.")
        else:
            # Build Word document in memory (no permanent server-side file save)
            doc = Document()
            doc.add_heading("Sample Rental Agreement Draft", 0)
            doc.add_paragraph("STUDENT DEMONSTRATION TEMPLATE — NOT LEGAL ADVICE")
            doc.add_heading("1. Parties", level=1)
            doc.add_paragraph(f"Landlord: {landlord.strip()}")
            doc.add_paragraph(f"Tenant: {tenant.strip()}")
            doc.add_heading("2. Property", level=1)
            doc.add_paragraph(address.strip())
            doc.add_heading("3. Rent and duration", level=1)
            doc.add_paragraph(f"Monthly rent: Rs. {rent:,.0f}")
            doc.add_paragraph(f"Duration: {duration} months")
            doc.add_paragraph(f"Start date: {start_date.strftime('%d %B %Y')}")
            doc.add_heading("4. Review", level=1)
            doc.add_paragraph("The parties should review this draft and obtain qualified advice before signing.")
            word_buffer = BytesIO()
            doc.save(word_buffer)
            word_bytes = word_buffer.getvalue()

            # Build PDF in memory
            pdf_buffer = BytesIO()
            styles = getSampleStyleSheet()
            story = [
                Paragraph("Sample Rental Agreement Draft", styles["Title"]),
                Spacer(1, 12),
                Paragraph("<b>STUDENT DEMONSTRATION TEMPLATE — NOT LEGAL ADVICE</b>", styles["Normal"]),
                Spacer(1, 12),
                Paragraph("<b>1. Parties</b>", styles["Heading2"]),
                Paragraph(f"Landlord: {landlord.strip()}", styles["Normal"]),
                Paragraph(f"Tenant: {tenant.strip()}", styles["Normal"]),
                Spacer(1, 8),
                Paragraph("<b>2. Property</b>", styles["Heading2"]),
                Paragraph(re.sub(r'&', '&amp;', address.strip()).replace('\n', '<br/>'), styles["Normal"]),
                Spacer(1, 8),
                Paragraph("<b>3. Rent and duration</b>", styles["Heading2"]),
                Paragraph(f"Monthly rent: Rs. {rent:,.0f}", styles["Normal"]),
                Paragraph(f"Duration: {duration} months", styles["Normal"]),
                Paragraph(f"Start date: {start_date.strftime('%d %B %Y')}", styles["Normal"]),
                Spacer(1, 8),
                Paragraph("<b>4. Review</b>", styles["Heading2"]),
                Paragraph("Review this draft and obtain qualified advice before signing.", styles["Normal"]),
            ]
            SimpleDocTemplate(pdf_buffer, pagesize=A4).build(story)
            pdf_bytes = pdf_buffer.getvalue()

            st.success("Draft generated successfully!")
            st.download_button("⬇️ Download Word (.docx)", data=word_bytes,
                               file_name="ShieldLaw_Rental_Draft.docx",
                               mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document")
            st.download_button("⬇️ Download PDF", data=pdf_bytes,
                               file_name="ShieldLaw_Rental_Draft.pdf", mime="application/pdf")
            st.caption("This is a demo template. Legal validity depends on jurisdiction and review.")

elif page == "Privacy Guard Demo":
    st.header("Privacy Guard & Ingestion — Demo")
    st.write("Upload a sample image. This demo re-encodes it in memory to remove EXIF metadata before offering a cleaned download.")
    uploaded = st.file_uploader("Upload an image (JPG/PNG)", type=["jpg", "jpeg", "png"])
    if uploaded:
        try:
            image = Image.open(BytesIO(uploaded.getvalue()))
            st.image(image, caption="Uploaded image preview", use_container_width=True)
            clean_buffer = BytesIO()
            # Re-encoding image without copying EXIF metadata
            if image.mode not in ("RGB", "L"):
                image = image.convert("RGB")
            image.save(clean_buffer, format="JPEG")
            st.success("Image re-encoded for this demo. EXIF metadata is not copied into the output.")
            st.download_button("Download cleaned image", data=clean_buffer.getvalue(),
                              file_name="cleaned_upload.jpg", mime="image/jpeg")
        except Exception as e:
            st.error(f"Could not process this image: {e}")

st.divider()
st.caption("ShieldLaw v2 | Student prototype | Sample-only content")
