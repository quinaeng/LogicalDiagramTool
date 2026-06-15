GRID_X = 20
GRID_Y = 12


def calculate_layout(
    nodes,
    levels,
    children_map
):

    positions = {}

    #
    # ルートノード検出
    #
    all_children = set()

    for children in children_map.values():
        all_children.update(children)

    roots = []

    for node in nodes:
        if node.hostname not in all_children:
            roots.append(node.hostname)

    logical_x = {}

    current_x = 0

    def assign_x(hostname):

        nonlocal current_x

        if hostname in logical_x:
            return logical_x[hostname]

        children = children_map.get(
            hostname,
            []
        )

        #
        # 葉ノード
        #
        if len(children) == 0:

            logical_x[hostname] = current_x

            current_x += 1

            return logical_x[hostname]

        #
        # 子ノードを先に配置
        #
        child_xs = []

        for child in children:
            child_xs.append(
                assign_x(child)
            )

        logical_x[hostname] = (
            min(child_xs) +
            max(child_xs)
        ) / 2

        return logical_x[hostname]

    #
    # ルートから配置
    #
    for root in roots:
        assign_x(root)

    #
    # 孤立ノード対策
    #
    for node in nodes:

        if node.hostname not in logical_x:

            logical_x[node.hostname] = current_x

            current_x += 1

    #
    # Excel座標へ変換
    #
    for hostname, level in levels.items():

        x = (
            int(
                logical_x[hostname] *
                GRID_X
            )
            + 2
        )

        y = (
            level *
            GRID_Y
        ) + 2

        positions[hostname] = (
            x,
            y
        )

        print(
            hostname,
            x,
            y
        )

    return positions
