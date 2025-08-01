import streamlit as st
import yfinance as yf
import plotly.graph_objs as go

st.title("📈 Real-Time Stock Market Dashboard")
stock = st.text_input("Enter stock symbol (e.g. AAPL or TCS.NS)", "AAPL")
if stock:
    data = yf.download(stock, period="1mo", interval="1d")
    if data.empty:
        st.error("No data. Try another symbol.")
    else:
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=data.index, y=data["Close"], name="Close Price"))
        fig.update_layout(title=f"{stock} Closing Price", xaxis_title="Date", yaxis_title="Price")
        st.plotly_chart(fig)