import pandas as pd
import numpy as np
import streamlit as st
import pickle
import requests

img_list = []
name_list = []
def get_img(movie_id):
    response = requests.get(f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=cccb2c0f491bcbeb7d866dbfadcbe2c9")
    data = response.json()
    data = data['poster_path']
    data = "https://image.tmdb.org/t/p/w500/" + data

    return data



def recommend(movie_title):
    new_list = []
    index = data_frame.index[data_frame['title'] == movie_title][0]
    sim_find = similarity[index]
    similar = sorted(list(enumerate(sim_find)), reverse=True, key= lambda x:x[1])[1:6]
    for i in similar:
        new_list.append(data_frame.iloc[i[0]].title)
    return new_list


data_dict = pickle.load(open('movie.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

data_frame = pd.DataFrame(data_dict)

st.title('Movie Recommender System')

option = st.selectbox(data_frame['title'].iloc[0], data_frame['title'].values)

if st.button('Recommend Me'):
    similar_return = recommend(option)
    for i in similar_return:
        new_index = data_frame.loc[data_frame['title'] == i, 'movie_id'].values[0]
        img_list.append(new_index)
        name_list.append(i)

    columns = st.columns(5)

    # Loop through images and display in each column
    for i in range(5):
        name = name_list[i]
        img = img_list[i]

        with columns[i]:  # Access each column by index
            st.text(name)
            st.image(get_img(img))  # Or st.image(get_img(img)) if using a function


