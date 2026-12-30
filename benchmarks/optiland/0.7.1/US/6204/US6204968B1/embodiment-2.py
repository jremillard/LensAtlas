"""Zoom lens, 8 elements, 38.2 to 147 mm, f/3.55 to 9.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (3.928, 21.121, 5.849646),
    2: (33.619, 2.875, 74.10877),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -0.0001008, 1.7197e-06, -1.7247e-08, 8.2125e-11, -7.2093e-13),
    6: (0.0, -5.2707e-05, 1.5108e-06, 3.3309e-09, -1.7757e-10, 6.0417e-15),
    11: (0.0, 1.2379e-05, 5.9111e-07, -4.0424e-08, 9.7489e-10, -9.0941e-12),
    13: (0.0, 1.7108e-05, -2.8707e-07, 5.7772e-09, -4.8868e-11, 1.6153e-13),
    14: (0.0, -4.5301e-06, -3.1847e-07, 5.6666e-09, -4.7316e-11, 1.3749e-13),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (29.916, 1.571, 1.84666),  # 1
        (23.932, 0.687, None),
        (23.477, 4.517, 1.5168),
        (69.47, d4, None),
        (-30.365, 1.277, 1.76683),  # 5
        (21.645, 1.964, None),
        (25.792, 2.602, 1.8335),
        (-259.608, 1.915, None),
        (25.444, 1.669, 1.8335),
        (12.325, 4.822, 1.51178),  # 10
        (-14.971, 1.08, None),
        (INF, d12, None),
        (-41.831, 3.634, 1.84506),
        (-24.936, 3.044, None),
        (-14.963, 1.178, 1.7545),  # 15
        (-2311.924, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6204968B1/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
