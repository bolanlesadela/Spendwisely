# import streamlit as st
# import pandas as pd
# import json
# import os
# from datetime import datetime
#
# # ---- Data handling ----
# DATA_FILE = "expenses.json"
#
# def load_expenses():
#     if os.path.exists(DATA_FILE):
#         with open(DATA_FILE, "r") as f:
#             return json.load(f)
#     return []
#
# def save_expenses(expenses):
#     with open(DATA_FILE, "w") as f:
#         json.dump(expenses, f, indent=2)
#
# # ---- Page config ----
# st.set_page_config(page_title="Student Expense Tracker", page_icon="💰", layout="centered")
#
# # ---- Custom CSS ----
# st.markdown("""
#     <style>
#         .main { padding-top: 2rem; }
#
#         [data-testid="stMetricValue"] {
#             font-size: 1.8rem;
#             font-weight: 700;
#         }
#
#         [data-testid="stMetricLabel"] {
#             font-size: 0.9rem;
#             color: #888;
#         }
#
#         .stButton > button {
#             border-radius: 8px;
#             font-weight: 600;
#             transition: 0.2s;
#         }
#
#         .stDataFrame {
#             border-radius: 12px;
#         }
#
#         .stProgress > div > div {
#             border-radius: 10px;
#         }
#
#         div[data-testid="column"] button {
#             background-color: transparent;
#             color: #ff4b4b;
#             border: 1px solid #ff4b4b;
#             border-radius: 6px;
#             padding: 0.2rem 0.5rem;
#             font-size: 0.8rem;
#         }
#
#         div[data-testid="column"] button:hover {
#             background-color: #ff4b4b;
#             color: white;
#         }
#     </style>
# """, unsafe_allow_html=True)
#
# # ---- Header ----
# st.title("Student Expense Tracker")
# st.caption("Stay on top of your spending.")
# st.divider()
#
# # ---- Budget Setup ----
# st.subheader("Monthly Budget")
# budget = st.number_input("Set your budget (₦)", min_value=0.0, step=500.0, value=50000.0)
# st.divider()
#
# # ---- Add Expense ----
# st.subheader("Add an Expense")
#
# col1, col2 = st.columns(2)
# with col1:
#     description = st.text_input("Description", placeholder="e.g. Lunch")
# with col2:
#     amount = st.number_input("Amount (₦)", min_value=0.0, step=50.0)
#
# category = st.selectbox("Category", ["Food", "Academics", "Transport", "Housing", "Health", "Social", "Airtime/Data", "Miscellaneous"])
# date = st.date_input("Date", value=datetime.today())
#
# if st.button("Add Expense", use_container_width=True):
#     if description and amount > 0:
#         expenses = load_expenses()
#         expenses.append({
#             "description": description,
#             "amount": amount,
#             "category": category,
#             "date": str(date)
#         })
#         save_expenses(expenses)
#         st.success(f"Added: {description} — ₦{amount:,.0f}")
#         st.rerun()
#     else:
#         st.error("Please fill in both description and amount.")
#
# st.divider()
#
# # ---- Load data ----
# expenses = load_expenses()
#
# if not expenses:
#     st.info("No expenses yet. Add your first one above.")
# else:
#     raw_df = pd.DataFrame(expenses)
#     total = raw_df["amount"].sum()
#     remaining = budget - total
#
#     # ---- Summary metrics ----
#     st.subheader("Summary")
#     col1, col2, col3 = st.columns(3)
#     col1.metric("Total Spent", f"₦{total:,.0f}")
#     col2.metric("Budget", f"₦{budget:,.0f}")
#     col3.metric("Remaining", f"₦{remaining:,.0f}", delta=f"₦{remaining:,.0f}", delta_color="normal" if remaining >= 0 else "inverse")
#
#     # ---- Progress bar ----
#     progress = min(total / budget, 1.0) if budget > 0 else 0
#     st.progress(progress)
#     if remaining < 0:
#         st.error(f"You are ₦{abs(remaining):,.0f} over budget!")
#     elif progress > 0.8:
#         st.warning("You are close to your budget limit.")
#     else:
#         st.success("You are within budget.")
#
#     st.divider()
#
#     # ---- Chart ----
#     st.subheader("Spending by Category")
#     chart_data = raw_df.groupby("category")["amount"].sum().reset_index()
#     chart_data.columns = ["Category", "Amount"]
#     st.bar_chart(chart_data.set_index("Category"))
#
#     st.divider()
#
#     # ---- Expenses table with delete ----
#     st.subheader("Your Expenses")
#     for i, expense in enumerate(expenses):
#         col1, col2, col3, col4, col5 = st.columns([3, 2, 2, 2, 1])
#         col1.write(expense["description"])
#         col2.write(expense["category"])
#         col3.write(f"₦{expense['amount']:,.0f}")
#         col4.write(expense["date"])
#         if col5.button("X", key=f"del_{i}"):
#             expenses.pop(i)
#             save_expenses(expenses)
#             st.rerun()







import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import json
import os
from datetime import datetime

DATA_FILE = "expenses.json"

def load_expenses():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=2)

CATEGORY_ICONS = {
    "Food": "", "Academics": "", "Transport": "",
    "Housing": "", "Health": "", "Social": "",
    "Airtime/Data": "", "Miscellaneous": ""
}

CATEGORY_COLORS = {
    "Food": "#E8590C", "Academics": "#3B82F6", "Transport": "#EAB308",
    "Housing": "#8B5CF6", "Health": "#22C55E", "Social": "#EC4899",
    "Airtime/Data": "#14B8A6", "Miscellaneous": "#94A3B8"
}

st.set_page_config(page_title="Spendwisely", page_icon="💳", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@400;500;600;700;800&family=Inter:wght@300;400;500&display=swap');

html, body, [class*="css"], .stApp {
    font-family: 'Inter', sans-serif !important;
    background-color: #0f0e0d !important;
    color: #f5f0eb !important;
}

#MainMenu, footer, header { visibility: hidden; }

.block-container { padding: 2.5rem 2rem !important; max-width: 780px !important; }

.stTextInput input, .stNumberInput input, .stDateInput input {
    background: #1c1a18 !important;
    border: 1px solid #2e2b28 !important;
    color: #f5f0eb !important;
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important;
}

.stTextInput input:focus, .stNumberInput input:focus {
    border-color: #E8590C !important;
    box-shadow: 0 0 0 2px rgba(232,89,12,0.15) !important;
}

.stSelectbox > div > div {
    background: #1c1a18 !important;
    border: 1px solid #2e2b28 !important;
    color: #f5f0eb !important;
    border-radius: 8px !important;
}

.stButton > button {
    background: #E8590C !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 500 !important;
    letter-spacing: 0.01em !important;
    box-shadow: 0 4px 12px rgba(232,89,12,0.25) !important;
    transition: all 0.2s !important;
}

.stButton > button:hover {
    background: #cf4f0a !important;
    box-shadow: 0 6px 16px rgba(232,89,12,0.35) !important;
    transform: translateY(-1px) !important;
}

.stProgress > div {
    background: #2e2b28 !important;
    border-radius: 6px !important;
    height: 5px !important;
}

.stProgress > div > div {
    background: #E8590C !important;
    border-radius: 6px !important;
}

[data-testid="stMetric"] {
    background: #1c1a18 !important;
    border: 1px solid #2e2b28 !important;
    border-radius: 12px !important;
    padding: 1.2rem 1.4rem !important;
    box-shadow: 0 4px 16px rgba(0,0,0,0.4) !important;
}

[data-testid="stMetricLabel"] p {
    font-size: 0.7rem !important;
    color: #7a7268 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.1em !important;
}

[data-testid="stMetricValue"] {
    font-family: 'Bricolage Grotesque', sans-serif !important;
    font-size: 1.5rem !important;
    font-weight: 700 !important;
    color: #f5f0eb !important;
}

hr { border-color: #2e2b28 !important; margin: 1.5rem 0 !important; }

.stSuccess > div { background: #1a2e1a !important; border: 1px solid #2d4a2d !important; border-radius: 8px !important; }
.stError > div { background: #2e1a1a !important; border: 1px solid #4a2d2d !important; border-radius: 8px !important; }
.stWarning > div { background: #2e2a1a !important; border: 1px solid #4a421d !important; border-radius: 8px !important; }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div style="margin-bottom:2rem">
    <div style="font-family:'Bricolage Grotesque',sans-serif;font-size:1.9rem;
    font-weight:800;color:#E8590C;letter-spacing:-0.02em;margin-bottom:0.2rem">
        Spendwisely
    </div>
    <div style="font-size:0.8rem;color:#7a7268;letter-spacing:0.02em">
        Student budget tracker
    </div>
</div>
""", unsafe_allow_html=True)

budget = st.number_input("Monthly Budget (₦)", min_value=0.0, step=500.0, value=50000.0)

st.markdown("<hr>", unsafe_allow_html=True)

st.markdown('<div style="font-family:Bricolage Grotesque,sans-serif;font-size:1rem;font-weight:600;margin-bottom:0.8rem;color:#f5f0eb">Add an Expense</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    description = st.text_input("Description", placeholder="e.g. Lunch")
with col2:
    amount = st.number_input("Amount (₦)", min_value=0.0, step=50.0)

col3, col4 = st.columns(2)
with col3:
    category = st.selectbox("Category", list(CATEGORY_ICONS.keys()))
with col4:
    date = st.date_input("Date", value=datetime.today())

if st.button("Add Expense", use_container_width=True):
    if description and amount > 0:
        expenses = load_expenses()
        expenses.append({"description": description, "amount": amount, "category": category, "date": str(date)})
        save_expenses(expenses)
        st.success(f"Added: {description} — ₦{amount:,.0f}")
        st.rerun()
    else:
        st.error("Please fill in description and amount.")

st.markdown("<hr>", unsafe_allow_html=True)

expenses = load_expenses()

if not expenses:
    st.markdown("""
    <div style="background:#1c1a18;border:1px solid #2e2b28;border-radius:12px;
    padding:2.5rem;text-align:center;color:#7a7268;font-size:0.85rem;
    box-shadow:0 4px 16px rgba(0,0,0,0.4)">
        No expenses yet. Add your first one above.
    </div>
    """, unsafe_allow_html=True)
else:
    raw_df = pd.DataFrame(expenses)
    total = raw_df["amount"].sum()
    remaining = budget - total
    progress = min(total / budget, 1.0) if budget > 0 else 0

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Spent", f"₦{total:,.0f}")
    with col2:
        st.metric("Budget", f"₦{budget:,.0f}")
    with col3:
        st.metric("Remaining", f"₦{remaining:,.0f}")

    st.markdown("<br>", unsafe_allow_html=True)
    st.progress(progress)

    if remaining < 0:
        st.error(f"You are ₦{abs(remaining):,.0f} over budget.")
    elif progress > 0.8:
        st.warning("You are close to your budget limit.")
    else:
        st.success("You are within budget.")

    st.markdown("<hr>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<div style="font-family:Bricolage Grotesque,sans-serif;font-size:0.9rem;font-weight:600;margin-bottom:0.5rem;color:#f5f0eb">Spending Over Time</div>', unsafe_allow_html=True)
        time_df = raw_df.copy()
        time_df["date"] = pd.to_datetime(time_df["date"])
        time_df = time_df.groupby("date")["amount"].sum().reset_index()
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=time_df["date"], y=time_df["amount"],
            mode='lines+markers',
            fill='tozeroy',
            fillcolor='rgba(232,89,12,0.07)',
            line=dict(color='#E8590C', width=2),
            marker=dict(color='#E8590C', size=6, line=dict(color='#0f0e0d', width=2)),
        ))
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Inter", color="#7a7268", size=11),
            xaxis=dict(showgrid=False, zeroline=False, tickformat="%b %d"),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.05)", zeroline=False, tickprefix="₦"),
            margin=dict(t=10, b=10, l=0, r=0),
            height=200, showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown('<div style="font-family:Bricolage Grotesque,sans-serif;font-size:0.9rem;font-weight:600;margin-bottom:0.5rem;color:#f5f0eb">By Category</div>', unsafe_allow_html=True)
        cat_df = raw_df.groupby("category")["amount"].sum().reset_index()
        colors = [CATEGORY_COLORS.get(c, "#94A3B8") for c in cat_df["category"]]
        fig2 = go.Figure(data=[go.Pie(
            labels=cat_df["category"], values=cat_df["amount"],
            hole=0.55,
            marker=dict(colors=colors, line=dict(color='#0f0e0d', width=2)),
            textinfo='none',
        )])
        fig2.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(family="Inter", color="#7a7268", size=11),
            margin=dict(t=10, b=10, l=0, r=0),
            height=200, showlegend=True,
            legend=dict(font=dict(size=10, color="#7a7268"), bgcolor="rgba(0,0,0,0)")
        )
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("<hr>", unsafe_allow_html=True)

    st.markdown('<div style="font-family:Bricolage Grotesque,sans-serif;font-size:0.9rem;font-weight:600;margin-bottom:0.8rem;color:#f5f0eb">All Expenses</div>', unsafe_allow_html=True)

    for i, expense in enumerate(expenses[::-1]):
        real_index = len(expenses) - 1 - i
        icon = CATEGORY_ICONS.get(expense["category"], "💸")
        color = CATEGORY_COLORS.get(expense["category"], "#94A3B8")
        col1, col2 = st.columns([10, 1])
        with col1:
            st.markdown(f"""
            <div style="display:flex;align-items:center;gap:0.9rem;
                background:#1c1a18;border-radius:10px;padding:0.85rem 1rem;
                border:1px solid #2e2b28;margin-bottom:0.4rem;
                box-shadow:0 4px 12px rgba(0,0,0,0.35)">
                <div style="width:36px;height:36px;border-radius:8px;background:#252220;
                    display:flex;align-items:center;justify-content:center;
                    font-size:0.95rem;flex-shrink:0">{icon}</div>
                <div style="flex:1">
                    <div style="font-size:0.88rem;font-weight:500;color:#f5f0eb">{expense['description']}</div>
                    <div style="font-size:0.72rem;color:#7a7268;margin-top:0.1rem">{expense['date']}</div>
                </div>
                <div style="font-size:0.68rem;padding:0.2rem 0.6rem;border-radius:6px;
                    background:{color}18;color:{color};border:1px solid {color}35;
                    font-weight:500;margin-right:0.5rem">{expense['category']}</div>
                <div style="font-family:'Bricolage Grotesque',sans-serif;font-size:0.9rem;
                    font-weight:600;color:#E8590C">-₦{expense['amount']:,.0f}</div>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("✕", key=f"del_{real_index}"):
                expenses.pop(real_index)
                save_expenses(expenses)
                st.rerun()