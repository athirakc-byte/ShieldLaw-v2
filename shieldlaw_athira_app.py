import streamlit as st
from io import BytesIO
from docx import Document
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from PIL import Image
import re

st.set_page_config(page_title="ShieldLaw v2", page_icon="🛡️", layout="wide")

st.title("🛡️ ShieldLaw v2")
st.caption("Consumer rights support • Document templates • Secure document handling")
st.info("Student prototype for demonstration. Generated templates are examples and are not legal advice.")

page = st.sidebar.radio("Navigate", ["Home", "Generate a Rental Agreement", "Privacy Guard Demo"])

if page == "Home":
    st.header("Welcome to ShieldLaw")
    st.write("ShieldLaw aims to help users review document concerns and create structured draft documents.")
    st.subheader("ShieldLaw v2 - Prototype Modules")
    c1, c2, c3 = st.columns(3)
    c1.metric("Document templates", "Ready to demo")
    c2.metric("Word export", "Enabled")
    c3.metric("PDF export", "Enabled")
    st.markdown("### Start here")
    st.write("Use the sidebar to open the rental agreement form or the privacy guard demonstration.")
    st.markdown("---")
    st.subheader("About ShieldLaw")
    st.write("""
    ShieldLaw v2 is a web-based platform designed to support
    consumer rights protection. It helps users review documents,
    identify possible concerns, protect image privacy, and generate
    structured legal draft documents.
    """)

    st.subheader("Core Features")
    st.markdown("""
    - **Privacy Guard:** Removes hidden image metadata.
    - **Document Assembly:** Generates Word and PDF documents.
    - **Guided Contract Forms:** Helps users prepare structured agreements.
    - **OCR & Wage Audit:** Supports document text extraction and wage calculations.
    - **Regulatory Semantic Search:** Helps users explore relevant legal provisions.
    """)	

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
st.caption("ShieldLaw v2 | Athira's student prototype | Sample-only content")
