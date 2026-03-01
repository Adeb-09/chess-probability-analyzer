import streamlit as st

st.title("Chess Match Predictor & Analysis")
st.write("A tool to calculate win probability based on Elo ratings.")
st.header("Elo Win Probability")

player1_name = st.text_input("White Player Name", "Player 1")
player1_elo = st.number_input(f"{player1_name} Elo", value=1200)
player2_name = st.text_input("Black Player Name", "Player 2")
player2_elo = st.number_input(f"{player2_name} Elo", value=1200)


rating_diff = player2_elo - player1_elo
exponent_val = rating_diff / 400
probability = 1 / (1 + (10 ** exponent_val))

st.subheader("Results:")
st.write(f"{player1_name} has a {round(probability * 100, 1)}% chance of winning.")
st.markdown("---")
st.header("Quick Material Count")
pawn_diff = st.number_input("White Pawns minus Black Pawns", value=0)
knight_diff = st.number_input("White Knights minus Black Knights", value=0)
total_score = (pawn_diff * 1) + (knight_diff * 3)

if total_score > 0:
    st.write(f"White is up by {total_score} points.")
elif total_score < 0:
    st.write(f"Black is up by {abs(total_score)} points.")
else:
    st.write("The material is currently equal.")