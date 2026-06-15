from openpyxl import Workbook
from openpyxl.styles import Border
from openpyxl.styles import Side
from openpyxl.styles import Alignment

from config import OUTPUT_DIR


NODE_WIDTH = 12
NODE_HEIGHT = 4

CELL_WIDTH = 2
CELL_HEIGHT = 10


def get_thin_side():

    return Side(
        border_style="thin",
        color="000000"
    )


def draw_node(
    ws,
    hostname,
    position
):

    col, row = position

    ws.cell(
        row=row,
        column=col
    ).value = hostname

    ws.merge_cells(
        start_row=row,
        start_column=col,
        end_row=row + NODE_HEIGHT - 1,
        end_column=col + NODE_WIDTH - 1
    )

    cell = ws.cell(
        row=row,
        column=col
    )

    cell.alignment = Alignment(
        horizontal="center",
        vertical="center"
    )

    thin = get_thin_side()

    border = Border(
        left=thin,
        right=thin,
        top=thin,
        bottom=thin
    )

    #
    # マージセルの左上だけに枠線
    #
    cell.border = border

def draw_vertical(
    ws,
    start_row,
    end_row,
    col
):

    thin = get_thin_side()

    if start_row > end_row:
        start_row, end_row = end_row, start_row

    for row in range(
        start_row,
        end_row + 1
    ):

        cell = ws.cell(
            row=row,
            column=col
        )

        cell.border = Border(
            left=thin,
            right=thin,
            top=cell.border.top,
            bottom=cell.border.bottom
        )

def draw_horizontal(
    ws,
    row,
    start_col,
    end_col
):

    thin = get_thin_side()

    if start_col > end_col:
        start_col, end_col = end_col, start_col

    for col in range(
        start_col,
        end_col + 1
    ):

        cell = ws.cell(
            row=row,
            column=col
        )

        cell.border = Border(
            left=cell.border.left,
            right=cell.border.right,
            top=thin,
            bottom=thin
        )

def get_node_bottom_center(
    position
):

    col, row = position

    return (
        col + (NODE_WIDTH // 2),
        row + NODE_HEIGHT
    )


def get_node_top_center(
    position
):

    col, row = position

    return (
        col + (NODE_WIDTH // 2),
        row
    )

def draw_text(
    ws,
    row,
    col,
    text
):

    ws.cell(
        row=row,
        column=col
    ).value = text

    ws.cell(
        row=row,
        column=col
    ).alignment = Alignment(
        horizontal="center",
        vertical="center"
    )

def draw_link(
    ws,
    src_position,
    dst_position,
    link
):

    src_x, src_y = get_node_bottom_center(
        src_position
    )

    dst_x, dst_y = get_node_top_center(
        dst_position
    )

    mid_y = src_y + 2

    print(
        f"{link.src_host}({src_position}) "
        f"-> "
        f"{link.dst_host}({dst_position})"
    )

    print(
        f"src=({src_x},{src_y}) "
        f"dst=({dst_x},{dst_y}) "
        f"mid_y={mid_y}"
    )

    label_x = (
        src_x + dst_x
    ) // 2

    draw_text(
        ws,
        mid_y - 1,
        label_x,
        link.src_if
    )

    draw_text(
        ws,
        mid_y,
        label_x,
        link.dst_if
    )

    draw_vertical(
        ws,
        src_y,
        mid_y,
        src_x
    )

    draw_horizontal(
        ws,
        mid_y,
        src_x,
        dst_x
    )

    draw_vertical(
        ws,
        mid_y,
        dst_y,
        dst_x
    )

def generate_excel(
    nodes,
    links,
    positions,
    children_map
):

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    wb = Workbook()

    ws = wb.active

    ws.title = "Network Diagram"

    for col in range(1, 300):

        ws.column_dimensions[
            ws.cell(
                row=1,
                column=col
            ).column_letter
        ].width = CELL_WIDTH

    for row in range(1, 300):

        ws.row_dimensions[
            row
        ].height = CELL_HEIGHT

    #
    # ノード
    #
    for node in nodes:

        draw_node(
            ws,
            node.hostname,
            positions[node.hostname]
        )

    #
    # リンク
    #
    for link in links:

        draw_link(
            ws,
            positions[link.src_host],
            positions[link.dst_host],
			link
        )

    output_file = (
        OUTPUT_DIR
        / "network.xlsx"
    )

    wb.save(
        output_file
    )

    print(
        f"Excel Saved: {output_file}"
    )


