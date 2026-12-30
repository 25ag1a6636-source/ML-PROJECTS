
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from textblob import TextBlob

# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="Sentiment Analysis System",
    page_icon="😊",
    layout="wide"
)

# -------------------------------
# TITLE
# -------------------------------

st.title("😊 Customer Sentiment Analysis")
st.markdown(
    "### Analyze customer feedback using Natural Language Processing"
)

# -------------------------------
# SAMPLE DATASET
# -------------------------------

data = {
    "Review": [
        "I love this product",
        "Amazing quality and excellent service",
        "Very happy with this purchase",
        "The product is wonderful",
        "Excellent experience",
        "I hate this product",
        "Very poor quality",
        "Worst service ever",
        "I am disappointed",
        "The product is terrible",
        "The product is okay",
        "Average experience",
        "Nothing special",
        "It is an ordinary product",
        "The service was normal"
    ]
}

df = pd.DataFrame(data)

# -------------------------------
# SENTIMENT FUNCTION
# -------------------------------

def analyze_sentiment(text):

    polarity = TextBlob(text).sentiment.polarity

    if polarity > 0:
        return "Positive"

    elif polarity < 0:
        return "Negative"

    else:
        return "Neutral"


df["Sentiment"] = df["Review"].apply(analyze_sentiment)

# -------------------------------
# SIDEBAR
# -------------------------------

st.sidebar.title("Navigation")

menu = st.sidebar.radio(
    "Select Menu",
    [
        "Home",
        "Sentiment Analysis",
        "Dataset",
        "Visualization"
    ]
)

# -------------------------------
# HOME PAGE
# -------------------------------

if menu == "Home":

    st.header("Dashboard Overview")

    total = len(df)

    positive = sum(df["Sentiment"] == "Positive")
    negative = sum(df["Sentiment"] == "Negative")
    neutral = sum(df["Sentiment"] == "Neutral")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Reviews", total)
    col2.metric("Positive", positive)
    col3.metric("Negative", negative)
    col4.metric("Neutral", neutral)

    st.success("Sentiment Analysis System is Ready!")

    st.write(
        "This application analyzes customer feedback "
        "and identifies positive, negative and neutral opinions."
    )

# -------------------------------
# SENTIMENT ANALYSIS PAGE
# -------------------------------

elif menu == "Sentiment Analysis":

    st.header("Analyze Customer Review")

    user_text = st.text_area(
        "Enter your review here",
        placeholder="Example: This product is excellent!"
    )

    if st.button("Analyze"):

        if user_text.strip():

            result = analyze_sentiment(user_text)

            polarity = TextBlob(user_text).sentiment.polarity

            st.subheader("Analysis Result")

            if result == "Positive":

                st.success("😊 Positive Sentiment")

            elif result == "Negative":

                st.error("😞 Negative Sentiment")

            else:

                st.warning("😐 Neutral Sentiment")

            st.write("Sentiment:", result)

            st.write("Polarity Score:", round(polarity, 3))

            st.progress(
                min(1.0, max(0.0, (polarity + 1) / 2))
            )

        else:

            st.warning("Please enter a review.")

# -------------------------------
# DATASET PAGE
# -------------------------------

elif menu == "Dataset":

    st.header("Customer Review Dataset")

    st.dataframe(
        df,
        use_container_width=True
    )

    uploaded_file = st.file_uploader(
        "Upload your own CSV dataset",
        type=["csv"]
    )

    if uploaded_file is not None:

        uploaded_df = pd.read_csv(uploaded_file)

        if "Review" in uploaded_df.columns:

            uploaded_df["Sentiment"] = (
                uploaded_df["Review"]
                .fillna("")
                .astype(str)
                .apply(analyze_sentiment)
            )

            st.subheader("Uploaded Dataset Results")

            st.dataframe(
                uploaded_df,
                use_container_width=True
            )

            csv = uploaded_df.to_csv(index=False).encode("utf-8")

            st.download_button(
                "Download Results",
                csv,
                "sentiment_results.csv",
                "text/csv"
            )

        else:

            st.error("CSV must contain a 'Review' column.")

# -------------------------------
# VISUALIZATION PAGE
# -------------------------------

elif menu == "Visualization":

    st.header("Sentiment Visualization")

    sentiment_counts = df["Sentiment"].value_counts()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Bar Chart")

        fig, ax = plt.subplots()

        sns.countplot(
            data=df,
            x="Sentiment",
            hue="Sentiment",
            palette={
                "Positive": "green",
                "Negative": "red",
                "Neutral": "orange"
            },
            legend=False,
            ax=ax
        )

        st.pyplot(fig)

        plt.close(fig)

    with col2:

        st.subheader("Pie Chart")

        fig, ax = plt.subplots()

        ax.pie(
            sentiment_counts.values,
            labels=sentiment_counts.index,
            autopct="%1.1f%%",
            startangle=90
        )

        ax.axis("equal")

        st.pyplot(fig)

        plt.close(fig)

    st.subheader("Sentiment Summary")

    st.bar_chart(sentiment_counts)

# -------------------------------
# FOOTER
# -------------------------------

st.sidebar.markdown("---")
st.sidebar.info(
    "Developed using Python, Streamlit and TextBlob"
)

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from textblob import TextBlob

# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="Sentiment Analysis System",
    page_icon="😊",
    layout="wide"
)

# -------------------------------
# TITLE
# -------------------------------

st.title("😊 Customer Sentiment Analysis")
st.markdown(
    "### Analyze customer feedback using Natural Language Processing"
)

# -------------------------------
# SAMPLE DATASET
# -------------------------------

data = {
    "Review": [
        "I love this product",
        "Amazing quality and excellent service",
        "Very happy with this purchase",
        "The product is wonderful",
        "Excellent experience",
        "I hate this product",
        "Very poor quality",
        "Worst service ever",
        "I am disappointed",
        "The product is terrible",
        "The product is okay",
        "Average experience",
        "Nothing special",
        "It is an ordinary product",
        "The service was normal"
    ]
}

df = pd.DataFrame(data)

# -------------------------------
# SENTIMENT FUNCTION
# -------------------------------

def analyze_sentiment(text):

    polarity = TextBlob(text).sentiment.polarity

    if polarity > 0:
        return "Positive"

    elif polarity < 0:
        return "Negative"

    else:
        return "Neutral"


df["Sentiment"] = df["Review"].apply(analyze_sentiment)

# -------------------------------
# SIDEBAR
# -------------------------------

st.sidebar.title("Navigation")

menu = st.sidebar.radio(
    "Select Menu",
    [
        "Dashboard",
        "Upload Data",
        "Analysis",
        "Settings"
    ],
    key="sidebar_menu"
)

# -------------------------------
# HOME PAGE
# -------------------------------

if menu == "Home":

    st.header("Dashboard Overview")

    total = len(df)

    positive = sum(df["Sentiment"] == "Positive")
    negative = sum(df["Sentiment"] == "Negative")
    neutral = sum(df["Sentiment"] == "Neutral")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Reviews", total)
    col2.metric("Positive", positive)
    col3.metric("Negative", negative)
    col4.metric("Neutral", neutral)

    st.success("Sentiment Analysis System is Ready!")

    st.write(
        "This application analyzes customer feedback "
        "and identifies positive, negative and neutral opinions."
    )

# -------------------------------
# SENTIMENT ANALYSIS PAGE
# -------------------------------

elif menu == "Sentiment Analysis":

    st.header("Analyze Customer Review")

    user_text = st.text_area(
        "Enter your review here",
        placeholder="Example: This product is excellent!"
    )

    if st.button("Analyze"):

        if user_text.strip():

            result = analyze_sentiment(user_text)

            polarity = TextBlob(user_text).sentiment.polarity

            st.subheader("Analysis Result")

            if result == "Positive":

                st.success("😊 Positive Sentiment")

            elif result == "Negative":

                st.error("😞 Negative Sentiment")

            else:

                st.warning("😐 Neutral Sentiment")

            st.write("Sentiment:", result)

            st.write("Polarity Score:", round(polarity, 3))

            st.progress(
                min(1.0, max(0.0, (polarity + 1) / 2))
            )

        else:

            st.warning("Please enter a review.")

# -------------------------------
# DATASET PAGE
# -------------------------------

elif menu == "Dataset":

    st.header("Customer Review Dataset")

    st.dataframe(
        df,
        use_container_width=True
    )

    uploaded_file = st.file_uploader(
        "Upload your own CSV dataset",
        type=["csv"]
    )

    if uploaded_file is not None:

        uploaded_df = pd.read_csv(uploaded_file)

        if "Review" in uploaded_df.columns:

            uploaded_df["Sentiment"] = (
                uploaded_df["Review"]
                .fillna("")
                .astype(str)
                .apply(analyze_sentiment)
            )

            st.subheader("Uploaded Dataset Results")

            st.dataframe(
                uploaded_df,
                use_container_width=True
            )

            csv = uploaded_df.to_csv(index=False).encode("utf-8")

            st.download_button(
                "Download Results",
                csv,
                "sentiment_results.csv",
                "text/csv"
            )

        else:

            st.error("CSV must contain a 'Review' column.")

# -------------------------------
# VISUALIZATION PAGE
# -------------------------------

elif menu == "Visualization":

    st.header("Sentiment Visualization")

    sentiment_counts = df["Sentiment"].value_counts()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Bar Chart")

        fig, ax = plt.subplots()

        sns.countplot(
            data=df,
            x="Sentiment",
            hue="Sentiment",
            palette={
                "Positive": "green",
                "Negative": "red",
                "Neutral": "orange"
            },
            legend=False,
            ax=ax
        )

        st.pyplot(fig)

        plt.close(fig)

    with col2:

        st.subheader("Pie Chart")

        fig, ax = plt.subplots()

        ax.pie(
            sentiment_counts.values,
            labels=sentiment_counts.index,
            autopct="%1.1f%%",
            startangle=90
        )

        ax.axis("equal")

        st.pyplot(fig)

        plt.close(fig)

    st.subheader("Sentiment Summary")

    st.bar_chart(sentiment_counts)

# -------------------------------
# FOOTER
# -------------------------------

st.sidebar.markdown("---")
st.sidebar.info(
    "Developed using Python, Streamlit and TextBlob"
)
