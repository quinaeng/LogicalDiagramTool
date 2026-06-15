from collections import defaultdict

from models.node import Node
from models.link import Link


def build_graph(connections):

    nodes = {}

    link_map = defaultdict(list)

    for conn in connections:

        #
        # Node生成
        #
        if conn.hostname not in nodes:

            nodes[conn.hostname] = Node(
                hostname=conn.hostname
            )

        if conn.peer_hostname not in nodes:

            nodes[conn.peer_hostname] = Node(
                hostname=conn.peer_hostname
            )

        #
        # 双方向でも同一リンクとして扱う
        #
        endpoint1 = (
            conn.hostname,
            conn.interface
        )

        endpoint2 = (
            conn.peer_hostname,
            conn.peer_interface
        )

        key = tuple(
            sorted(
                [
                    endpoint1,
                    endpoint2
                ]
            )
        )

        link_map[key].append(
            conn
        )

    links = []

    for key, conn_list in link_map.items():

        first = conn_list[0]

        vlan_list = []

        for conn in conn_list:

            if conn.vlan not in vlan_list:

                vlan_list.append(
                    conn.vlan
                )

        if len(vlan_list) > 1:

            link_type = "TRUNK"

        else:

            link_type = "ACCESS"

        links.append(
            Link(
                src_host=first.hostname,
                src_if=first.interface,
                src_ip=first.ipaddress,

                dst_host=first.peer_hostname,
                dst_if=first.peer_interface,
                dst_ip=first.peer_ipaddress,

                vlans=vlan_list,
                link_type=link_type
            )
        )

    return (
        list(nodes.values()),
        links
    )
