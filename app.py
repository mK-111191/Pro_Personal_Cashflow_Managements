
import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title='Personal Expense Tracker',layout='wide')
DATA=Path('transactions.csv')
if not DATA.exists():
    pd.DataFrame(columns=['Date','Type','Category','Description','Amount']).to_csv(DATA,index=False)

st.title('💰 Personal Expense Tracker')
menu=st.sidebar.selectbox('Menu',['Add Transaction','Dashboard'])

if menu=='Add Transaction':
    with st.form('trx'):
        d=st.date_input('Date')
        t=st.selectbox('Type',['Inflow','Outflow'])
        c=st.text_input('Category')
        desc=st.text_input('Description')
        a=st.number_input('Amount',min_value=0.0)
        s=st.form_submit_button('Save')
    if s:
        df=pd.read_csv(DATA)
        df.loc[len(df)]=[d,t,c,desc,a]
        df.to_csv(DATA,index=False)
        st.success('Saved')
else:
    df=pd.read_csv(DATA)
    st.dataframe(df,use_container_width=True)
    if not df.empty:
        st.metric('Total Inflow',df[df.Type=='Inflow']['Amount'].sum())
        st.metric('Total Outflow',df[df.Type=='Outflow']['Amount'].sum())
        csv=df.to_csv(index=False)
        st.download_button('Download CSV',csv,'transactions.csv')
