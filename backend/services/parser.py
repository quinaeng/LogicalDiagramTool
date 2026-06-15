from models.connection import Connection


def parse_connections(text: str):

    connections = []

    for line in text.splitlines():

        line = line.strip()

        if not line:
            continue

        row = [
            x.strip()
            for x in line.split(",")
        ]

        if len(row) != 7:

            raise ValueError(
                f"入力フォーマット不正: {line}"
            )

        connections.append(
            Connection(
                hostname=row[0],
                interface=row[1],
                ipaddress=row[2],

                peer_hostname=row[3],
                peer_interface=row[4],
                peer_ipaddress=row[5],

                vlan=row[6]
            )
        )

    return connections
