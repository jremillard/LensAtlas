"""Zoom lens, 8 elements, 6.69 to 64.4 mm, f/2.9 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.34  # no value depends on it

POSITIONS = {  # d3, d8, d13, d15
    1: (0.5, 19.85, 2.49, 8.33),
    2: (10.61, 7.04, 4.61, 10.77),
    3: (14.68, 1.0, 26.53, 2.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.63459e-06, -1.18044e-09, -1.70586e-11, 0.0),
    4: (0.0, -0.000154983, -8.6519e-07, 2.35494e-08, 0.0),
    5: (0.0, 2.96564e-05, 3.83241e-06, -2.66946e-08, 0.0),
    6: (0.0, 0.000213456, 4.91618e-06, -1.6631e-08, 0.0),
    10: (-0.527, -0.000139959, -6.45759e-06, 2.84186e-07, -1.67153e-08),
    11: (3.946, -9.31231e-05, -3.47217e-06, 1.91271e-07, -1.20338e-08),
    12: (0.0, -0.000191512, -9.96001e-07, 1.03747e-09, 0.0),
    13: (0.0, -7.69643e-05, -5.20371e-09, 1.75203e-09, 0.0),
    14: (0.283, -3.44497e-05, -1.44842e-06, -7.76251e-08, -1.04632e-09),
    15: (0.0, 5.01569e-05, 5.86547e-08, -3.10515e-07, 4.71891e-09),
}  # fmt: skip


def rows(d3, d8, d13, d15):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (26.441, 1.0, 2.0017),  # 1
        (17.392, 3.95, 1.76802),
        (-99.096, d3, None),
        (-191.773, 1.0, 1.883),
        (9.192, 2.5, None),  # 5
        (-22.216, 0.8, 1.883),
        (15.409, 2.25, 2.0017),
        (-56.881, d8, None),
        (INF, 0.5, None),
        (5.818, 3.2, 1.497),  # 10
        (-34.734, 0.1, None),
        (7.753, 1.62, 1.84666),
        (4.527, d13, None),
        (13.155, 2.2, 1.497),
        (-156.816, d15, None),  # 15
        (INF, 0.5, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.41, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7430079B2/example-1")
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
