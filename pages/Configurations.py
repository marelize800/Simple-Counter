import streamlit as st
import time

st.title('Configure')
st.text('Configure pricing,quantities and more')
st.divider()
st.markdown('''
	<style>
	.stApp{
	background-color: #211812;
	color: #e6bb83
	}
	.stButton Button{
	background-color: #503b2c;
	color: #111
	}
	.stMetric Label {
	color: #111;
	}
	.stMarkdownEllipsis {
	color: #e6bb83;
	}
	.stSidebar{
	background-color: #211812;
	color: #e6bb83
	}
	.st-key-money{
	color: blue
	}
	hr{
	border-color: #e6bb83 !important
	}
	.stContainer{
	background-color: red;
	}

	div[role="slider"]{
	background-color: blue !important;
	}
	</style>''',unsafe_allow_html=True)

st.subheader('Whats your goal this month?')
with st.form('set-goal'):
	goal_value = st.number_input('Goal',step=10)
	if st.form_submit_button('Set my goal'):
		st.session_state.goal = goal_value
		st.balloons()
		time.sleep(2)
		st.rerun()

st.subheader('Whats your price per cup this month?')
with st.form('cup-price'):
	cup_price = st.number_input('Price',step=1)
	if st.form_submit_button('Set my price'):
		st.session_state.price = cup_price
		st.balloons()
		time.sleep(2)
		st.rerun()
