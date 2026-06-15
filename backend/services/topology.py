from collections import deque


def calculate_levels(
    nodes,
    links
):

    children = {}
    parents = {}

    for node in nodes:

        children[node.hostname] = []
        parents[node.hostname] = []

    for link in links:

        children[link.src_host].append(
            link.dst_host
        )

        parents[link.dst_host].append(
            link.src_host
        )

    roots = []

    for hostname in parents:

        if len(parents[hostname]) == 0:

            roots.append(
                hostname
            )

    if not roots:

        roots.append(
            nodes[0].hostname
        )

    levels = {}

    queue = deque()

    for root in roots:

        levels[root] = 0

        queue.append(
            root
        )

    while queue:

        current = queue.popleft()

        current_level = levels[current]

        for child in children[current]:

            if child not in levels:

                levels[child] = (
                    current_level + 1
                )

                queue.append(
                    child
                )

    return levels


def build_children_map(
    links
):

    children_map = {}

    for link in links:

        if link.src_host not in children_map:

            children_map[
                link.src_host
            ] = []

        children_map[
            link.src_host
        ].append(
            link.dst_host
        )

    return children_map
