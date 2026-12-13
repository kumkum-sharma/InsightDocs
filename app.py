import streamlit as st
from pypdf import PdfReader

st.title("InsightDocs")
st.subheader("AI-Powered Document Assistant")

st.write("Here upload a PDF and ask your questions")

uploaded_file = st.file_uploader("Choose a PDF", type=["pdf"])

if uploaded_file is not None:
    st.success("PDF uploaded successfully")

    pdf_reader = PdfReader(uploaded_file) #Read the PDF

    total_pages = len(pdf_reader.pages) #Count the pages

    st.write(f"Total pages: {total_pages}")

    # Extract text from each page
    for page_number, page in enumerate(pdf_reader.pages, start=1):

        page_text = page.extract_text() or ""
        cleaned_text = " ".join(page_text.split()) #Extracted text

        with st.expander(f"Page {page_number}"):

            if page_text.strip():
                st.write(page_text)
            else:
                st.warning("No readable text found on this page.")
