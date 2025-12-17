import streamlit as st

# Set page background color to light yellow and title color to red
st.markdown(
	"""
	<style>
	.stApp {
		background-color: #FFFFE0;
	}
	.stApp h1 {
		color: #ff0000 !important;
	}
	</style>
	""",
	unsafe_allow_html=True,
)

st.title("Admin Block")
st.write("Admission")
st.image("admin.jpeg")