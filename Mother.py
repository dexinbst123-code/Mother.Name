import streamlit as st

# Page config
st.set_page_config(page_title="Happy Mother's Day 💐", page_icon="💖", layout="centered")

# Title
st.title("💖 Happy Mother's Day 💖")

# Subtitle
st.markdown("### A small app to celebrate the most special person in our lives!")

# Image
st.image("https://images.unsplash.com/photo-1529336953121-ad5a0d43d0d2", caption="Love you Mom 💐")

# Message box
st.markdown("## 💌 Write a message for your Mom")
message = st.text_area("Your Message", "Dear Mom, you are the best!")

# Button
if st.button("💖 Send Love"):
    st.success("Your message has been sent with love! 💕")
    st.balloons()
    st.markdown(f"### 💌 Your Message:\n{message}")

# Special section
st.markdown("---")
st.markdown("## 🌸 Why Moms Are Special")
st.write("- Always caring 💖")
st.write("- Always supportive 🌟")
st.write("- Always loving 💕")

# Footer
st.markdown("---")
st.markdown("Thanks Mom")
