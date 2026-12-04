import streamlit as st

st.set_page_config(
    page_title="Supply Chain Game Arcade",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
:root { color-scheme: dark; }
.stApp { background: linear-gradient(135deg, #0b1322 0%, #111d32 56%, #162842 100%); }
[data-testid="stSidebar"] { background: #101b2c; }
[data-testid="stMetric"] { background: #17263b; border: 1px solid #2b405b; padding: 14px; border-radius: 14px; }
.stButton > button, .stFormSubmitButton > button { border-radius: 10px; font-weight: 700; }
div[data-testid="stTabs"] button { font-weight: 700; }
</style>
""", unsafe_allow_html=True)

QUIZ = [
    {
        "question": "A product sells 20 units per day. Supplier lead time is 5 days and safety stock is 30 units. What is the reorder point?",
        "options": ["100 units", "130 units", "150 units", "600 units"],
        "answer": "130 units",
        "why": "Reorder point = demand during lead time + safety stock = (20 × 5) + 30 = 130 units.",
    },
    {
        "question": "Forecast is 1,000 units and actual demand is 1,100 units. What is the forecast bias direction?",
        "options": ["Over-forecast", "Under-forecast", "No bias", "Cannot tell"],
        "answer": "Under-forecast",
        "why": "The forecast was 100 units below actual demand, so this is an under-forecast.",
    },
    {
        "question": "Which measure describes the average absolute forecast error as a percentage of actual demand?",
        "options": ["MAPE", "Fill rate", "Inventory turns", "Lead time"],
        "answer": "MAPE",
        "why": "MAPE averages absolute percentage errors across the periods being measured.",
    },
    {
        "question": "A shipment arrives late but complete. Which service dimension was missed?",
        "options": ["In-full", "On-time", "Forecast value add", "Inventory accuracy"],
        "answer": "On-time",
        "why": "The order was complete, but it missed its promised delivery timing.",
    },
    {
        "question": "What is the main purpose of safety stock?",
        "options": ["Cover uncertainty in demand or supply", "Increase average lead time", "Replace cycle stock", "Eliminate forecasting"],
        "answer": "Cover uncertainty in demand or supply",
        "why": "Safety stock is a buffer against variability in demand, replenishment, or both.",
    },
]

FORECAST_ROUNDS = [
    {"name": "Monsoon Snack Launch", "history": [760, 810, 790, 850, 920, 980], "actual": 1040, "range": (650, 1400), "hint": "Demand has been rising steadily; account for the recent launch lift."},
    {"name": "Festival Family Pack", "history": [1120, 1080, 1160, 1210, 1270, 1390], "actual": 1510, "range": (900, 1900), "hint": "The final weeks show stronger-than-usual seasonal growth."},
    {"name": "Quiet Season Cereal", "history": [980, 950, 970, 920, 900, 890], "actual": 845, "range": (600, 1250), "hint": "The recent trend is gently declining."},
]

INVENTORY_ROUNDS = [
    {"name": "Pune Distribution Hub", "daily": 24, "lead": 4, "safety": 35, "stock": 48, "range": (0, 180)},
    {"name": "Chennai Regional Depot", "daily": 18, "lead": 6, "safety": 42, "stock": 71, "range": (0, 200)},
    {"name": "Jaipur E-commerce Node", "daily": 31, "lead": 3, "safety": 28, "stock": 25, "range": (0, 180)},
]


def init_state():
    defaults = {
        "quiz_index": 0, "quiz_score": 0, "quiz_answered": False,
        "quiz_feedback": "", "quiz_correct": False,
        "forecast_index": 0, "forecast_result": None, "forecast_score": 0,
        "inventory_index": 0, "inventory_result": None, "inventory_score": 0,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def reset_game():
    for key in list(st.session_state.keys()):
        if key.startswith(("quiz_", "forecast_", "inventory_")):
            del st.session_state[key]
    init_state()


init_state()

st.title("🎮 Supply Chain Game Arcade")
st.caption("Quick, fictional challenges to sharpen your planning instincts—no workbook or sign-in required.")

with st.sidebar:
    st.header("🏅 Your session")
    total = st.session_state.quiz_score + st.session_state.forecast_score + st.session_state.inventory_score
    st.metric("Points earned", total)
    st.caption("Scores stay in this browser session only.")
    if st.button("↻ Start a fresh session", use_container_width=True):
        reset_game()
        st.rerun()
    st.divider()
    st.markdown("**Arcade guide**")
    st.markdown("🧠 Quick quiz  \n📈 Forecast challenge  \n📦 Inventory puzzle")

quiz_tab, forecast_tab, inventory_tab = st.tabs(["🧠 Quick Quiz", "📈 Forecast Challenge", "📦 Inventory Puzzle"])

with quiz_tab:
    st.subheader("Supply-chain quick quiz")
    idx = st.session_state.quiz_index
    if idx >= len(QUIZ):
        st.success(f"Quiz complete! You scored **{st.session_state.quiz_score} / {len(QUIZ) * 10}** points.")
        st.progress(1.0)
        if st.button("Play the quiz again", key="quiz_replay"):
            st.session_state.quiz_index = 0
            st.session_state.quiz_score = 0
            st.session_state.quiz_answered = False
            st.session_state.quiz_feedback = ""
            st.rerun()
    else:
        q = QUIZ[idx]
        st.progress(idx / len(QUIZ), text=f"Question {idx + 1} of {len(QUIZ)} · {st.session_state.quiz_score} correct")
        st.markdown(f"### {q['question']}")
        if not st.session_state.quiz_answered:
            with st.form(f"quiz_form_{idx}"):
                choice = st.radio("Choose your answer", q["options"], index=None)
                submitted = st.form_submit_button("Lock in answer", type="primary")
            if submitted:
                if choice is None:
                    st.warning("Choose an answer before submitting.")
                else:
                    correct = choice == q["answer"]
                    st.session_state.quiz_correct = correct
                    st.session_state.quiz_feedback = q["why"]
                    st.session_state.quiz_answered = True
                    if correct:
                        st.session_state.quiz_score += 10
                    st.rerun()
        else:
            if st.session_state.quiz_correct:
                st.success("Correct! +10 points")
            else:
                st.info(f"Not quite—the answer is **{q['answer']}**.")
            st.write(st.session_state.quiz_feedback)
            if st.button("Next question →", key=f"quiz_next_{idx}", type="primary"):
                st.session_state.quiz_index += 1
                st.session_state.quiz_answered = False
                st.session_state.quiz_feedback = ""
                st.rerun()

with forecast_tab:
    st.subheader("Forecast the next period")
    st.write("Review the fictional demand history, then submit your forecast. Closer estimates earn more points.")
    idx = st.session_state.forecast_index
    if idx >= len(FORECAST_ROUNDS):
        st.success(f"Forecast challenge complete! You earned **{st.session_state.forecast_score} / 300** points.")
        if st.button("Replay forecast challenge", key="forecast_replay"):
            st.session_state.forecast_index = 0
            st.session_state.forecast_score = 0
            st.session_state.forecast_result = None
            st.rerun()
    else:
        r = FORECAST_ROUNDS[idx]
        st.progress(idx / len(FORECAST_ROUNDS), text=f"Scenario {idx + 1} of {len(FORECAST_ROUNDS)}")
        st.markdown(f"### {r['name']}")
        st.caption(r["hint"])
        st.bar_chart({"Weekly demand": r["history"]}, height=220)
        result = st.session_state.forecast_result
        if result is None:
            low, high = r["range"]
            with st.form(f"forecast_form_{idx}"):
                guess = st.slider("Your forecast for next week (units)", min_value=low, max_value=high, value=(low + high) // 2, step=10)
                submitted = st.form_submit_button("Submit forecast", type="primary")
            if submitted:
                actual = r["actual"]
                error_pct = abs(guess - actual) / actual * 100
                points = max(0, round(100 - error_pct * 4))
                st.session_state.forecast_score += points
                st.session_state.forecast_result = {"guess": guess, "actual": actual, "error_pct": error_pct, "points": points}
                st.rerun()
        else:
            st.metric("Your forecast", f"{result['guess']:,} units", delta=f"{result['points']} points")
            st.metric("Actual demand", f"{result['actual']:,} units", delta=f"{result['error_pct']:.1f}% absolute error", delta_color="inverse")
            st.write(f"You earned **{result['points']} / 100** points. Use recent trend and seasonality clues to improve the next estimate.")
            if st.button("Next scenario →", key=f"forecast_next_{idx}", type="primary"):
                st.session_state.forecast_index += 1
                st.session_state.forecast_result = None
                st.rerun()

with inventory_tab:
    st.subheader("Set a replenishment order")
    st.write("Choose an order quantity that protects service without carrying unnecessary stock.")
    idx = st.session_state.inventory_index
    if idx >= len(INVENTORY_ROUNDS):
        st.success(f"Inventory puzzle complete! You earned **{st.session_state.inventory_score} / 300** points.")
        if st.button("Replay inventory puzzle", key="inventory_replay"):
            st.session_state.inventory_index = 0
            st.session_state.inventory_score = 0
            st.session_state.inventory_result = None
            st.rerun()
    else:
        r = INVENTORY_ROUNDS[idx]
        target = max(0, r["daily"] * r["lead"] + r["safety"] - r["stock"])
        st.progress(idx / len(INVENTORY_ROUNDS), text=f"Scenario {idx + 1} of {len(INVENTORY_ROUNDS)}")
        st.markdown(f"### {r['name']}")
        a, b, c = st.columns(3)
        a.metric("On-hand stock", f"{r['stock']} units")
        b.metric("Average demand", f"{r['daily']} units/day")
        c.metric("Supplier lead time", f"{r['lead']} days")
        st.info(f"Target safety stock: **{r['safety']} units**. Choose the replenishment quantity.")
        result = st.session_state.inventory_result
        if result is None:
            low, high = r["range"]
            with st.form(f"inventory_form_{idx}"):
                order = st.slider("Order quantity (units)", min_value=low, max_value=high, value=min(high, max(low, target)), step=1)
                submitted = st.form_submit_button("Place practice order", type="primary")
            if submitted:
                deviation = abs(order - target)
                points = max(0, 100 - deviation)
                st.session_state.inventory_score += points
                st.session_state.inventory_result = {"order": order, "target": target, "points": points, "deviation": deviation}
                st.rerun()
        else:
            st.metric("Your order", f"{result['order']} units", delta=f"{result['points']} points")
            st.write(f"A replenishment of **{result['target']} units** reaches the target position: demand during lead time + safety stock − on hand.")
            st.caption(f"Your order was {result['deviation']} units from the target. This is a simplified learning scenario; real policies may include pack sizes, open orders, and review cycles.")
            if st.button("Next scenario →", key=f"inventory_next_{idx}", type="primary"):
                st.session_state.inventory_index += 1
                st.session_state.inventory_result = None
                st.rerun()

st.divider()
st.caption("Learning arcade · Scenarios are fictional and designed for practice, not operational decisions.")
