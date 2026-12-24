"""Tic-Tac-Toe AI: project yahan se chalta hai  ->  streamlit run frontend/main.py

main.py : game ka logic (state, clicks, AI turn, comparison)
ui.py   : sirf design (SVG, CSS, pages)
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backend"))

import time

import streamlit as st

import ui
from minimax import HUMAN, AI, EMPTY, check_winner
from minimax import get_best_move as minimax_best_move
from alpha_beta import get_best_move as ab_best_move
from alpha_beta import alpha_beta


@st.cache_resource(show_spinner=False)
def opening_comparison():
    """Khali board ka result hamesha same hai, is liye sirf ek baar nikalo."""
    results = []
    for name, search in [("Minimax", minimax_best_move), ("Alpha-Beta", ab_best_move)]:
        start = time.perf_counter()
        move, score, nodes = search([EMPTY] * 9)
        ms = (time.perf_counter() - start) * 1000
        results.append({"Algorithm": name, "Move": move, "Score": score,
                        "Nodes": nodes, "Time (ms)": round(ms, 3)})
    return results


def run_ai_turn():
    """Dono algorithms ko same board par chalao, time aur nodes note karo,
    phir selected algorithm wali move khelo."""
    board = st.session_state.board
    if board == [EMPTY] * 9:
        results = opening_comparison()
    else:
        results = []
        for name, search in [("Minimax", minimax_best_move), ("Alpha-Beta", ab_best_move)]:
            start = time.perf_counter()
            move, score, nodes = search(board[:])
            ms = (time.perf_counter() - start) * 1000
            results.append({"Algorithm": name, "Move": move, "Score": score,
                            "Nodes": nodes, "Time (ms)": round(ms, 3)})

    st.session_state.comparison = results
    chosen = next((r["Move"] for r in results if r["Algorithm"] == st.session_state.algo), None)
    if chosen is not None:
        board[chosen] = AI
        st.session_state.history.append({"player": "AI", "cell": chosen, "stats": results})


                                                                               

def restart():
    """Naya game. Score waisa hi rehta hai."""
    st.session_state.board = [EMPTY] * 9
    st.session_state.history = []
    st.session_state.comparison = None
    st.session_state.counted = False
    st.session_state.started = False
    st.session_state.ai_pending = False


def start_game():
    """Start Game button. Agar AI ki pehli bari hai to AI chalega."""
    if check_winner(st.session_state.board) is not None:
        restart()
    if not st.session_state.started:
        st.session_state.started = True
        st.session_state.ai_pending = st.session_state.starter == "AI"


def handle_click(i):
    """Human ne cell i par click kiya."""
    board = st.session_state.board
    if not st.session_state.started or st.session_state.ai_pending:
        return
    if board[i] != EMPTY or check_winner(board) is not None:
        return                                                               
    board[i] = HUMAN
    st.session_state.history.append({"player": "You", "cell": i, "stats": None})
    if check_winner(board) is None:
        run_ai_turn()


def update_score():
    """Har khatam game ka result sirf ek baar gino."""
    result = check_winner(st.session_state.board)
    if result is not None and not st.session_state.counted:
        st.session_state.score[result] += 1
        st.session_state.counted = True


                                                                               

@st.cache_data(show_spinner=False)
def value(board, ai_to_move):
    """1 = AI jeet sakta hai, 0 = draw, -1 = human jeet sakta hai."""
    score = alpha_beta(list(board), 0, -1000, 1000, ai_to_move, {"nodes": 0})
    return (score > 0) - (score < 0)


def optimal_moves(history):
    """Wo moves gino jin se player ka best result kharab nahi hua."""
    board = [EMPTY] * 9
    good = 0
    for move in history:
        is_ai = move["player"] == "AI"
        before = value(tuple(board), is_ai)
        board[move["cell"]] = AI if is_ai else HUMAN
        good += value(tuple(board), not is_ai) == before
    return good


                                                                               

ui.setup_page()

                                         
if "board" not in st.session_state:
    st.session_state.algo = "Minimax"
    st.session_state.starter = "Human"
    st.session_state.score = {HUMAN: 0, AI: 0, "Draw": 0}
    restart()

page = st.query_params.get("page", "home")

if page == "home":
    ui.show_home()
else:
    update_score()
    ui.render_game(page, restart, start_game, handle_click, optimal_moves)
    if page == "game" and st.session_state.ai_pending:
        time.sleep(0.5)
        st.session_state.ai_pending = False
        run_ai_turn()
        st.rerun()
