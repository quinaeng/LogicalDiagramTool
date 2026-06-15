from dataclasses import dataclass


@dataclass
class Link:

    src_host: str
    src_if: str
    src_ip: str

    dst_host: str
    dst_if: str
    dst_ip: str

    vlans: list[str]

    link_type: str
