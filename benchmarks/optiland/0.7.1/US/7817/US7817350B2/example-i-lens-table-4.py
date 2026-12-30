"""Zoom lens, 6 elements, 4.76 to 15.91 mm, f/3.33 to 5.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (15.72, 2.78, 5.819545),
    2: (6.65, 8.44, 5.331332),
    3: (1.93, 17.87, 3.9994),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.713953, -0.000366962, 6.98415e-06, -8.06128e-07, 3.17119e-08, -4.09395e-10),
    3: (-0.559363, -5.61116e-05, 2.42043e-06, -4.40355e-07, 1.98271e-08, -2.68197e-10),
    6: (-0.558819, 0.000184074, 4.56058e-05, -3.48862e-06, -5.73009e-07, 1.31573e-07),
    9: (0.0, -0.000566137, 2.59802e-05, -0.000111568, 4.27182e-05, -5.68923e-06),
    11: (0.0, 0.000324793, -1.82952e-05, -1.74384e-06, 1.19184e-07, -2.44258e-09),
    12: (0.0, 0.000814331, -6.08137e-05, 9.65844e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (300.0, 1.1, 1.8047),  # 1
        (5.281, 1.674, None),
        (9.265, 1.965, 1.9972),
        (22.687, d4, None),
        (INF, 0.0, None),  # 5
        (4.438, 2.276, 1.8047),
        (-7.816, 0.4, 1.7552),
        (3.866, 0.721, None),
        (13.611, 1.007, 1.52996),
        (-19.473, d10, None),  # 10
        (18.777, 1.637, 1.66547),
        (-29.474, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7817350B2/example-i-lens-table-4")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
