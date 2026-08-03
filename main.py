import streamlit as st
import pandas as pd

st.title("CHG EP Calculator")
startDate = st.date_input(label="Start Date")
dur = int(st.number_input(
    label="Duration (months)",
    min_value=1,
    value=4,
    step=1,
))
rent = st.number_input(label="Rent")

# Create one percentage and payment month for each month in the program.
kcr_percent = [1 - (month / dur) for month in range(dur)]
payment_months = [
    pd.Timestamp(startDate) + pd.DateOffset(months=month)
    for month in range(dur)
]

df = pd.DataFrame({
    "Month": [month.strftime("%B %Y") for month in payment_months],
    "Rent": rent,
    "KCR %": kcr_percent,
})

df["Participant %"] = 1 - df["KCR %"]
df["KCR Pays"] = (df["Rent"] * df["KCR %"]).round(2)
df["Participant Pays"] = (df["Rent"] * df["Participant %"]).round(2)

st.dataframe(
    df.style.format({
        "Rent": "${:,.2f}",
        "KCR %": "{:.1%}",
        "Participant %": "{:.1%}",
        "KCR Pays": "${:,.2f}",
        "Participant Pays": "${:,.2f}",
    }),
    hide_index=True,
)
