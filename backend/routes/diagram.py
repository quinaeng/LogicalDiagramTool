from flask import Blueprint
from flask import request
from flask import send_file

from services.parser import parse_connections
from services.excel_generator import generate_excel

diagram_bp = Blueprint(
    "diagram",
    __name__
)

@diagram_bp.route(
    "/generate",
    methods=["POST"]
)
def generate():

    text = request.json["data"]

    connections = parse_connections(text)

    output_file = "../output/network.xlsx"

    generate_excel(
        connections,
        output_file
    )

    return send_file(
        output_file,
        as_attachment=True
    )
