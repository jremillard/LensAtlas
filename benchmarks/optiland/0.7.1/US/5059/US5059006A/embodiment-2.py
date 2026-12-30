"""Zoom lens, 10 elements, 36 to 102 mm, f/3.23 to 7.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d19
    1: (13.23, 12.266, 7.814413),
    2: (8.31, 3.194, 34.75453),
    3: (0.379, 0.215, 66.53695),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 9.74275e-06, 1.931299e-07, -1.966416e-09),
    17: (0.0, 2.084409e-05, 2.096973e-07, -6.287605e-10),
}  # fmt: skip


def rows(d4, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-63.083, 1.4, 1.755),  # 1
        (24.354, 1.14, None),
        (25.796, 4.59, 1.64769),
        (827.455, d4, None),
        (21.205, 3.52, 1.713),  # 5
        (-42.52, 0.7, 1.84666),
        (-77.129, 0.9, None),
        (INF, 0.8, None),
        (17.643, 2.08, 1.56384),
        (74.787, 0.81, None),  # 10
        (-40.77, 3.7, 1.834),
        (15.448, 2.4, None),
        (33.403, 2.56, 1.56384),
        (-21.094, d14, None),
        (-29.037, 4.098, 1.58144),  # 15
        (-15.564, 3.572, None),
        (-13.129, 2.174, 1.8042),
        (1666.86, 3.316, 1.84666),
        (-61.09, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5059006A/embodiment-2")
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
