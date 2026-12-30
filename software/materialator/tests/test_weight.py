import pytest

from materialator.get_weight import MM3_PER_CM3, compute_volume, get_weight


CUBE_STL = """solid cube
facet normal 0 0 0
  outer loop
    vertex 0 0 0
    vertex 0 10 0
    vertex 10 10 0
  endloop
endfacet
facet normal 0 0 0
  outer loop
    vertex 0 0 0
    vertex 10 10 0
    vertex 10 0 0
  endloop
endfacet
facet normal 0 0 0
  outer loop
    vertex 0 0 10
    vertex 10 0 10
    vertex 10 10 10
  endloop
endfacet
facet normal 0 0 0
  outer loop
    vertex 0 0 10
    vertex 10 10 10
    vertex 0 10 10
  endloop
endfacet
facet normal 0 0 0
  outer loop
    vertex 0 0 0
    vertex 10 0 0
    vertex 10 0 10
  endloop
endfacet
facet normal 0 0 0
  outer loop
    vertex 0 0 0
    vertex 10 0 10
    vertex 0 0 10
  endloop
endfacet
facet normal 0 0 0
  outer loop
    vertex 0 10 0
    vertex 0 10 10
    vertex 10 10 10
  endloop
endfacet
facet normal 0 0 0
  outer loop
    vertex 0 10 0
    vertex 10 10 10
    vertex 10 10 0
  endloop
endfacet
facet normal 0 0 0
  outer loop
    vertex 0 0 0
    vertex 0 0 10
    vertex 0 10 10
  endloop
endfacet
facet normal 0 0 0
  outer loop
    vertex 0 0 0
    vertex 0 10 10
    vertex 0 10 0
  endloop
endfacet
facet normal 0 0 0
  outer loop
    vertex 10 0 0
    vertex 10 10 0
    vertex 10 10 10
  endloop
endfacet
facet normal 0 0 0
  outer loop
    vertex 10 0 0
    vertex 10 10 10
    vertex 10 0 10
  endloop
endfacet
endsolid cube
"""


def write_cube(tmp_path):
    stl_file = tmp_path / "cube.stl"
    stl_file.write_text(CUBE_STL, encoding="ascii")
    return str(stl_file)


def test_compute_volume_cube_is_in_mm3(tmp_path):
    stl_file = write_cube(tmp_path)
    assert compute_volume(stl_file) == pytest.approx(1000.0)


def test_weight_converts_mm3_to_cm3(tmp_path):
    stl_file = write_cube(tmp_path)
    # 1000 mm³ = 1 cm³; 9ct gold density is 11.3 g/cm³
    assert get_weight(stl_file, "9ct gold") == pytest.approx(11.3)


def test_weight_rejects_unknown_material(tmp_path):
    stl_file = write_cube(tmp_path)
    with pytest.raises(ValueError, match="Unsupported material"):
        get_weight(stl_file, "unobtainium")


def test_mm3_constant():
    assert MM3_PER_CM3 == 1000.0
