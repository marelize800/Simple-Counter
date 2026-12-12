import streamlit as st
from lib.db_handler import create_db, display_data,update
import time
import pandas as pd
from datetime import datetime
import sqlite3 as sq

if 'price' not in st.session_state:
	st.session_state.price = 5
if 'goal' not in st.session_state:
	st.session_state.goal = 1
if 'goal_reached' not in st.session_state:
	st.session_state.goal_reached = False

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

	.st-key-reset Button{
	background-color: #ff0000;
	color: #ffffff;
	}
	hr{
	border-color: #e6bb83 !important
	}

	</style>
	''', unsafe_allow_html=True)

create_db()
data = display_data()
con = sq.connect('assets.db')
df = pd.read_sql_query('SELECT * FROM users',con)

con.close()

# st.dataframe(df)

json_data = df.to_json(orient='records', indent=4)

now = datetime.now()
now.strftime('%H_%M_%d')



st.title('The Coffee Club')
st.text('Every Cup Counts')
st.download_button('Download Backup',data=json_data,file_name=f'{now}.json')
st.divider()

c1,c2 = st.columns(2)
with c1.container(border=True):
	st.subheader('Current balance')
	money = sum(row[2] for row in data)*st.session_state.price
	st.metric('Rand', f'R {money}.00')

with c2.container(border=True):
	st.subheader('Cups Served')
	total_cups = sum(row[2] for row in data)
	st.metric('Cups', f'{total_cups}')

with st.container(border=True):
	st.subheader('Savings Goal')
	c1,c2 = st.columns(2,vertical_alignment='center')
	current = sum(row[2] for row in data)*st.session_state.price
	cur = round((current/st.session_state.goal)*100,1)
	c1.subheader(f'R {current} / R {st.session_state.goal}')
	c2.metric('Goal %',value=cur)
	if current >= st.session_state.goal:
		if not st.session_state.goal_reached:
			st.toast('You reached your goal')
			st.balloons()
			st.session_state.goal_reached = True

st.header('Customers')
with st.container(border=True, key='customer_card_1'):
	c1,c2 = st.columns([0.6,0.4],vertical_alignment='center')
	with c1:
		st.header(data[0][1])
		st.text(f'{data[0][2]} coffees served')
	with c2:
		if st.button(f'+ Coffee {data[0][1]}'):
			name = data[0][1]
			qty = data[0][2]+1
			update(name,qty)
			st.balloons()
			time.sleep(2)
			st.rerun()


with st.container(border=True, key='customer_card_2'):
	c1,c2 = st.columns([0.6,0.4],vertical_alignment='center')
	with c1:
		st.header(data[1][1])
		st.text(f'{data[1][2]} coffees served')
	with c2:
		if st.button(f'+ Coffee {data[1][1]}'):
			name = data[1][1]
			qty = data[1][2]+1
			update(name,qty)
			st.balloons()
			time.sleep(2)
			st.rerun()

with st.container(border=True, key='customer_card_3'):
	c1,c2 = st.columns([0.6,0.4],vertical_alignment='center')
	with c1:
		st.header(data[2][1])
		st.text(f'{data[2][2]} coffees served')
	with c2:
		if st.button(f'+ Coffee {data[2][1]}'):
			name = data[2][1]
			qty = data[2][2]+1
			update(name,qty)
			st.balloons()
			time.sleep(2)
			st.rerun()

if st.button("RESET",key='reset'):
	names = ['Francois','Andre','Marelize']
	for name in names:
		update(name,0)
		st.session_state.goal = 1
		st.session_state.goal_reached = False
	st.info('Data reset.')
	st.rerun()
