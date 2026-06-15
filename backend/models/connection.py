from dataclasses import dataclass


@dataclass
class Connection:

    hostname: str
    interface: str
    ipaddress: str

    peer_hostname: str
    peer_interface: str
    peer_ipaddress: str

    vlan: str
