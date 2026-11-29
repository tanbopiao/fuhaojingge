"""符号晶格核心算子。铭文：符号成格，语义同构。"""
from __future__ import annotations
from typing import Dict, List, Set, Tuple


class Lattice:
    """晶格：符号结点 + 有向关系边。只增不删。"""

    def __init__(self) -> None:
        self.nodes: List[str] = []
        self.edges: Set[Tuple[str, str, str]] = set()  # (src, rel, dst)

    def add(self, symbol: str) -> "Lattice":
        if symbol not in self.nodes:
            self.nodes.append(symbol)
        return self

    def relate(self, src: str, rel: str, dst: str) -> "Lattice":
        self.add(src); self.add(dst)
        self.edges.add((src, rel, dst))
        return self

    def structure(self) -> Set[Tuple[str, str, int]]:
        """抽象结构：把符号替换为序号，只留关系骨架。"""
        idx = {s: i for i, s in enumerate(self.nodes)}
        return {(idx[a], r, idx[b]) for a, r, b in self.edges}


def isomorphic(a: Lattice, b: Lattice) -> bool:
    """同构判定（骨架级）：两格抽象结构完全一致即同构。"""
    return a.structure() == b.structure() and len(a.nodes) == len(b.nodes)

_lattice = Lattice()

def add_relation(src: str, rel: str, dst: str):
    _lattice.relate(src, rel, dst)
    return {"nodes": len(_lattice.nodes), "edges": len(_lattice.edges)}

def structure():
    return {"structure": sorted(_lattice.structure())}

DISPATCH = {"add_relation": add_relation, "structure": structure}
TOOLS_META = {
  "add_relation": {"desc": "符号晶格：添加关系（符号成格）", "schema": {"type": "object", "properties": {"src": {"type": "string"}, "rel": {"type": "string"}, "dst": {"type": "string"}}, "required": ["src", "rel", "dst"]}},
  "structure": {"desc": "查看晶格抽象结构", "schema": {"type": "object", "properties": {}}},
}
