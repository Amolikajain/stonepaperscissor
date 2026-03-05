import random
cscore =0
hscore = 0

while True:
    print(f"current scores you - {hscore} computer - {cscore}\n")
    user = int(input("1 for stone, 2 for paper , 3 for scissors choose:- "))

    com = random.randint(1,3)

    if user ==1 and com ==3:
        print("you won the round\n")

    elif user ==2 and com ==1:
        hscore +=1
        print("you won the round\n")
    elif user ==3 and com ==2:
        hscore +=1
        print("you won the round/n")
    elif user== com:
        print("it was a draw")
    else:
         cscore +=1
         print("com won the match")
    if cscore ==5:
        print("computer won the match")
    elif hscore == 5:
        print("you won")
        break
import streamlit as st
import random

st.title("🪨📄✂️ Stone Paper Scissors Game")

# Session states to store scores
if "hscore" not in st.session_state:
    st.session_state.hscore = 0

if "cscore" not in st.session_state:
    st.session_state.cscore = 0

choices = {1: "Stone", 2: "Paper", 3: "Scissors"}

st.subheader(f"Current Score:")
st.write(f"**You:** {st.session_state.hscore} | **Computer:** {st.session_state.cscore}")

st.write("### Choose your move:")
user_choice = st.radio("Select One:", ["Stone", "Paper", "Scissors"])

if st.button("Play"):
    user = ["Stone", "Paper", "Scissors"].index(user_choice) + 1
    com = random.randint(1, 3)

    st.write(f"**You selected:** {choices[user]}")
    st.write(f"**Computer selected:** {choices[com]}")

    if user == com:
        st.info("It's a draw!")
    elif (user == 1 and com == 3) or (user == 2 and com == 1) or (user == 3 and com == 2):
        st.session_state.hscore += 1
        st.success("You won this round!")
    else:
        st.session_state.cscore += 1
        st.error("Computer won this round!")

    # Check final winner
    if st.session_state.hscore == 5:
        st.success("🎉 YOU WON THE MATCH! 🎉")
        st.session_state.hscore = 0
        st.session_state.cscore = 0

    elif st.session_state.cscore == 5:
        st.error("💀 COMPUTER WON THE MATCH! 💀")
        st.session_state.hscore = 0
        st.session_state.cscore = 0

# Reset Button
if st.button("Reset Game"):
    st.session_state.hscore = 0
    st.session_state.cscore = 0
    st.info("Game reset successfully!")

