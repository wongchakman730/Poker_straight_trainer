from flask import Flask, jsonify, request
from poker.cards import full_deck, remaining_deck, Card
from poker.board import random_board, random_dgs_board, random_oesd_board, random_dgs_or_oesd_board
from poker.straight import find_all_dgs_combos, find_all_oesd_combos, explain_draw
import os

app = Flask(__name__, static_folder="static", static_url_path="")


@app.route("/")
def index():
    return app.send_static_file("index.html")


@app.route("/api/board", methods=["GET"])
def api_board():
    n = int(request.args.get("n", 3))
    draw_type = request.args.get("type", "dgs")
    guaranteed = request.args.get("guaranteed", "true") == "true"

    generators = {
        ("dgs", True): random_dgs_board,
        ("oesd", True): random_oesd_board,
        ("both", True): random_dgs_or_oesd_board,
    }
    gen = generators.get((draw_type, guaranteed))
    board = gen(n) if gen else random_board(n)

    combos = {}
    if draw_type in ("dgs", "both"):
        for rp, data in find_all_dgs_combos(board).items():
            combos[rp[0] + rp[1]] = {"label": "DGS", "count": len(data),
                                       "draws": [{"seq": list(s), "gap": g} for s, g in data[0]["draws"]]}
    if draw_type in ("oesd", "both"):
        for rp, data in find_all_oesd_combos(board).items():
            key = rp[0] + rp[1]
            if key in combos:
                combos[key]["label"] = "DGS + OESD"
                combos[key]["draws"] += [{"seq": list(s), "gap": g} for s, g in data[0]["draws"]]
            else:
                combos[key] = {"label": "OESD", "count": len(data),
                               "draws": [{"seq": list(s), "gap": g} for s, g in data[0]["draws"]]}

    return jsonify({
        "board": [{"r": c.rank, "s": c.suit} for c in board],
        "combos": combos,
    })


def run_web():
    app.run(debug=True, port=5000)
