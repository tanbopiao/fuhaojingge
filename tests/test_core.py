import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from fuhaojingge.core import Lattice, isomorphic


def test_symbols_form_lattice():
    g = Lattice().add("水").relate("水", "润下", "海")
    assert g.nodes == ["水", "海"] and len(g.edges) == 1


def test_same_structure_is_isomorphic():
    a = Lattice().relate("水", "润", "海").relate("海", "纳", "川")
    b = Lattice().relate("x", "润", "y").relate("y", "纳", "z")
    assert isomorphic(a, b)
    c = Lattice().relate("x", "润", "y")
    assert not isomorphic(a, c)
