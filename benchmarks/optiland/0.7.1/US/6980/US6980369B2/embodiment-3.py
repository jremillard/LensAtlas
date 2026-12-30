"""Zoom lens, 4 elements, 2.24 to 4.47 mm, f/2.87 to 4.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.11  # no value depends on it

POSITIONS = {  # d5, d9, d12, d14
    1: (4.825, 0.85, 1.791, 0.991997),
    2: (2.455, 3.81, 1.201, 0.981684),
    3: (0.85, 5.616, 1.0, 0.967233),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.163, 0.0005249683, -0.0001770215, 1.40082e-05, -1.039591e-06, -5.994064e-08),
    11: (0.0, 0.00033896, 3.1822e-05, 1.9647e-06, 1.6626e-07, 0.0),
    12: (0.0, 0.00645457, -0.00241503, 0.000458197, 7e-05, 0.0),
}  # fmt: skip


def rows(d5, d9, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (8.5, 1.5, 1.50914),  # 1
        (3.087, 2.0, None),
        (23.126, 5.0, 1.50914),
        (10.029, 0.23, None),
        (INF, d5, None),  # 5
        (INF, 0.15, None),
        (5.664, 1.5, 1.5168),
        (-5.664, 0.0, None),
        (INF, d9, None),
        (INF, 0.0, None),  # 10
        (7.233, 1.35, 1.50914),
        (-9.541, d12, None),
        (INF, 0.9, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6980369B2/embodiment-3")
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
