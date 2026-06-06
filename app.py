import streamlit as st
import pandas as pd

st.title("📊 CSV Analyst Bot")

uploaded_file = st.file_uploader(
    "Upload CSV",
    type=["csv"]
)

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    print(df.head())

    st.subheader("Dataset Info")

    st.write("Rows:", len(df))
    st.write("Columns:", len(df.columns))
    print(df.dtypes)

    total_revenue = df["revenue"].sum()

    total_orders = len(df)

    avg_order_value = (
            total_revenue / total_orders
    )

    top_drink = (
        df.groupby("drink")["qty"]
        .sum()
        .idxmax()
    )

    top_revenue_drink = (
        df.groupby("drink")["revenue"]
        .sum()
        .idxmax()
    )

    best_hour = (
        df.groupby("hour")["revenue"]
        .sum()
        .idxmax()
    )

    # Hien thi KPI
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Revenue",
        f"{total_revenue:,.0f}"
    )

    col2.metric(
        "Orders",
        total_orders
    )

    col3.metric(
        "Top Drink",
        top_drink
    )

    col4, col5 = st.columns(2)

    col4.metric(
        "Best Hour",
        f"{best_hour}:00"
    )

    col5.metric(
        "Avg Order",
        f"{avg_order_value:,.0f}"
    )

    st.write(df.head())


    # CHARTS
    revenue_by_drink = (
        df.groupby("drink")["revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    st.subheader("Revenue by Drink")

    st.bar_chart(revenue_by_drink)

    revenue_by_hour = (
        df.groupby("hour")["revenue"]
        .sum()
    )

    st.subheader("Revenue by Hour")

    st.line_chart(revenue_by_hour)

    drink_summary = (
        df.groupby("drink")
        .agg({
            "qty": "sum",
            "revenue": "sum"
        })
        .sort_values(
            "revenue",
            ascending=False
        )
    )

    st.subheader("Drink Performance")

    st.dataframe(
        drink_summary,
        use_container_width=True
    )

    # AI summary
    if top_drink != top_revenue_drink:

        insight = (
            f"{top_drink} sold the most units, "
            f"while {top_revenue_drink} generated the most revenue."
        )

    else:
        insight = (
            f"{top_drink} led both sales volume and revenue."
        )

    summary = f"""
    Revenue reached {total_revenue:,.0f} VND.
    
    A total of {total_orders} orders were recorded.
    
    Average order value was {avg_order_value:,.0f} VND.
    
    {insight}
    
    Peak sales occured at {best_hour}:00.
    
    Recommendation:
    Maintain sufficient stock of {top_drink} and focus staffing around {best_hour}:00.
    """

    st.subheader("🤖 AI Summary")

    st.success(summary)

    # Chat with CSV
    st.subheader("💬 Ask Your Data")

    question = st.text_input(
        "Ask a question"
    )

    if question:

        q = question.lower()

        if (
                "top drink" in q
                or "best selling" in q
                or "sold most" in q
        ):
            st.success(
                f"The top-selling drink is {top_drink}."
            )


        elif (
                "revenue" in q
                or "sales" in q
        ):
            st.success(
                f"Total revenue is {total_revenue:,.0f} VND"
            )

        elif (
                "hour" in q
                or "busy" in q
                or "peak" in q
        ):
            st.success(
                f"Peak sales occurred at {best_hour}:00."
            )

        else:
            st.warning(
                "I don't understand that question yet."
            )

        # Nhan dien drink
        drinks = [
            "latte",
            "matcha",
            "americano"
        ]

        selected_drink = None

        for drink in drinks:

            if drink in q:
                selected_drink = drink
                break

        # Hoi so luong sale
        if (
                selected_drink
                and (
                "how many" in q
                or "sold" in q
                or "qty" in q
        )
        ):

            total_qty = (
                df[
                    df["drink"].str.lower()
                    == selected_drink
                    ]["qty"].sum()
            )

            st.success(
                f"{total_qty} {selected_drink.title()} units were sold."
            )

        # Hoi revenue 1 drink
        elif (
                selected_drink
                and "revenue" in q
        ):

            drink_revenue = (
                df[
                    df["drink"].str.lower()
                    == selected_drink
                    ]["revenue"].sum()
            )

            st.success(
                f"{selected_drink.title()} generated "
                f"{drink_revenue:,.0f} VND revenue."
            )

        # Drink doanh thu thap nhat

        elif (
                "promote" in q
                or "marketing" in q
        ):
            worst_drink = revenue_by_drink

            st.success(
                f"You should promote {worst_drink},"
                f"as it currently generates the lowest revenue."

            )

        elif (
            "stock" in q
        ):
            st.success(
                f"Consider incereasing stock for {top_drink}."
            )

        elif(
            "most money" in q
            or "highest revenue" in q
        ):

            st.success(
                f"{top_revenue_drink} generates the most revenue."
            )

        elif "staff" in q:

            if total_orders > 250:

                st.success(
                    "Sales volume is high. "
                    "Additional staff may help during peak hours."
                )

            else:

                st.success(
                    "Current staffing appears sufficient."
                )



