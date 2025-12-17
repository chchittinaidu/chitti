import streamlit as st

# Set page background color to light yellow
st.markdown(
	"""
	<style>
	.stApp {
		background-color: #FFFFE0;
	}
	</style>
	""",
	unsafe_allow_html=True,
)

st.write("Application")
st.image("logo.jpeg")