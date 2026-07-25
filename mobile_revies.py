import streamlit as st
import pandas as pd
import array as np
import warnings

from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics.pairwise import cosine_similarity


df=pd.read_csv("cleaned_df (1).csv")

#encoding

brand_encoder=LabelEncoder()

df['brand']=brand_encoder.fit_transform(df['brand'])

sentiment_encoder=LabelEncoder()

df['sentiment']=sentiment_encoder.fit_transform(df['sentiment'])

feature=[
    "price_usd",
    "sentiment",
    "rating"
    
]

x=df[feature]

#scaling

scaler=StandardScaler()

x_scaled=scaler.fit_transform(x)

#streamlit web

st.title("Global Mobile Reviwes")

#user input

user_brand=st.selectbox("Brand",
                    brand_encoder.classes_
                       )

user_rating=st.selectbox("Rating",
                         [1,2,3,4,5]
             
)

user_sentiment=st.selectbox("Sentiment",
                        sentiment_encoder.classes_
                            )

user_price=st.number_input("Price",
                  min_value=0.0
                           )



#recommendation system

if st.button("Recommend Mobiles"):

    sentiment_value=sentiment_encoder.transform([user_sentiment])[0]

    brand_value=brand_encoder.transform([user_brand])[0]

    user_df=pd.DataFrame({
          "price_usd":[user_price],
          
          "sentiment":[sentiment_value],
          "rating":[user_rating]
    })

    print(user_df.columns)

    user_scaled=scaler.transform(user_df)

    similarity=cosine_similarity(x_scaled,user_scaled)

    df["similarity"]=similarity

    recommendations = df.sort_values(
        by="similarity",
        ascending=False
    ).head(20)

    recommendations["sentiment"] = sentiment_encoder.inverse_transform(
        recommendations["sentiment"]

    )
    recommendations["brand"] = brand_encoder.inverse_transform(
        recommendations["brand"]

    
    )

    st.subheader("Top 20 Recommended Mobiles")

    st.dataframe(
        recommendations[
            [
                "brand",
                "model",
                "price_usd",
                "rating",
                "camera_rating",
                "battery_life_rating",
                "design_rating",
                "sentiment",
                "similarity"
            ]
        ]
    )

    





