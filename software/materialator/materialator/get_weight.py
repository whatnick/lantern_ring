material_table = {
    "9ct gold": 11.3
}

# Densities are in g/cm³, while STL coordinates are in millimetres.
MM3_PER_CM3 = 1000.0

from stl import Mesh


def compute_volume(stl_file: str) -> float:
    mesh = Mesh.from_file(stl_file)
    mass = mesh.get_mass_properties()[0]
    return mass


def get_weight(stl_file: str, material: str) -> float:
    if material not in material_table:
        raise ValueError(f"Unsupported material: {material}")
    density = material_table[material]
    volume_cm3 = compute_volume(stl_file) / MM3_PER_CM3
    return density * volume_cm3
