from flask import Flask
from flask import render_template
from flask import request

from services.parser import parse_connections
from services.graph_builder import build_graph
from services.topology import calculate_levels
from services.topology import build_children_map
from services.layout import calculate_layout
from services.excel_generator import generate_excel

app = Flask(__name__)


@app.route("/")
def index():

    return render_template(
        "index.html"
    )


@app.route(
    "/generate",
    methods=["POST"]
)
def generate():

    text = request.form[
        "connection_data"
    ]

    connections = parse_connections(
        text
    )

    nodes, links = build_graph(
        connections
    )

    print(
        "===== Nodes ====="
    )

    for node in nodes:

        print(node)

    print(
        "===== Links ====="
    )

    for link in links:

        print(link)

    levels = calculate_levels(
        nodes,
        links
    )

    children_map = build_children_map(
        links
    )

    print(
        "===== Children Map ====="
    )

    print(children_map)

    for parent, children in children_map.items():

        print(
            f"{parent}: {children}"
        )

    print(
        "===== Levels ====="
    )

    for hostname, level in levels.items():

        print(
            f"{hostname}: {level}"
        )

    positions = calculate_layout(
        nodes,
        levels,
        children_map
    )

    print(
        "===== Positions ====="
    )

    for hostname, position in positions.items():

        print(
            f"{hostname}: {position}"
        )

    generate_excel(
        nodes,
        links,
        positions,
		children_map
    )

    return {
        "status": "success"
    }


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
