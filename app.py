import streamlit as st

st.title("📚 MCQ Generator from Notes")

uploaded_file = st.file_uploader("Upload your Notes (.txt)", type=["txt"])

if uploaded_file is not None:

    notes = uploaded_file.read().decode("utf-8")

    st.subheader("Uploaded Notes")
    st.write(notes)

    st.subheader("Generated MCQs")

    sentences = notes.split(".")

    count = 1

    for sentence in sentences:

        sentence = sentence.strip()

        if len(sentence) > 10:

            st.write(f"### Q{count}. {sentence}?")

            st.write("A. True")
            st.write("B. False")
            st.write("**Answer: A**")

            st.write("----------------------")

            count += 1

        if count > 5:
            break