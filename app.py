import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="Trading Analysis App", layout="wide", page_icon="📊")
st.title("XAU/USD Trading Analysis")
st.caption("Aplicație interactivă de analiză a prețului aurului")

# Sidebar
st.sidebar.header("Setări")
period = st.sidebar.selectbox("Perioadă", ["1mo", "3mo", "6mo", "1y", "2y", "5y"], index=3)
show_sma = st.sidebar.checkbox("Arată SMA 20 & 50", value=True)

# Load data
@st.cache_data
def load_data(period):
    df = yf.download("GC=F", period=period)
    df = df.reset_index()
    df["SMA_20"] = df["Close"].rolling(20).mean()
    df["SMA_50"] = df["Close"].rolling(50).mean()
    return df

data = load_data(period)

# Metrics
col1, col2, col3 = st.columns(3)
current_price = data["Close"].iloc[-1]
change = ((data["Close"].iloc[-1] / data["Close"].iloc[0]) - 1) * 100
col1.metric("Preț actual", f"${current_price:.2f}")
col2.metric("Schimbare perioadă", f"{change:+.2f}%")
col3.metric("Max perioadă", f"${data['High'].max():.2f}")

# Chart
fig = go.Figure()
fig.add_trace(go.Scatter(x=data["Date"], y=data["Close"], name="Preț închidere", line=dict(color="#00ff88")))
if show_sma:
    fig.add_trace(go.Scatter(x=data["Date"], y=data["SMA_20"], name="SMA 20", line=dict(dash="dash")))
    fig.add_trace(go.Scatter(x=data["Date"], y=data["SMA_50"], name="SMA 50", line=dict(dash="dot")))
fig.update_layout(template="plotly_dark", height=500, title="Evoluție preț")
st.plotly_chart(fig, use_container_width=True)

# Data table
st.subheader("Date recente")
st.dataframe(data.tail(15)[["Date", "Open", "High", "Low", "Close", "Volume"]].round(2), use_container_width=True)

st.success("Aplicație gata de folosit. Poți rula local sau deploy pe Streamlit Cloud.")
