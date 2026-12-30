"""Zoom lens, 9 elements, 6.58 to 31.99 mm, f/2.72 to 4.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d7, d15, d17
    1: (1.05, 10.16, 2.8, 1.74),
    2: (4.58, 5.92, 2.06, 3.64),
    3: (8.85, 3.32, 3.71, 3.89),
    4: (11.09, 1.97, 6.49, 3.03),
    5: (12.28, 0.7, 10.81, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.946, 4.84159e-05, 9.45464e-06, -4.44388e-07, 6.75559e-09),
    5: (0.0, -0.000613111, -1.65534e-05, 8.4286e-08, -7.94179e-08),
    9: (0.0, -0.000291618, -2.8173e-05, 2.58747e-07, -1.14929e-07),
    13: (0.0, 0.000446072, -5.02786e-05, -1.55359e-05, 7.63152e-07),
    14: (-40.532, -0.00523184, -0.000537771, -7.03569e-05, 1.5276e-05),
    15: (0.0, -8.21368e-05, -0.000372623, 4.36786e-06, 6.53299e-06),
    17: (0.0, -0.000592248, 2.07817e-05, -1.00456e-06, 1.94084e-08),
}  # fmt: skip


def rows(d3, d7, d15, d17):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (17.095, 0.9, 1.84666),  # 1
        (13.518, 3.4, 1.497),
        (-101.177, d3, None),
        (-16.982, 1.0, 1.8061),
        (4.929, 1.27, None),  # 5
        (8.068, 1.8, 1.92286),
        (21.452, d7, None),
        (INF, 0.0, None),
        (4.501, 2.2, 1.51633),
        (-9.014, 0.5, 1.7552),  # 10
        (-292.165, 0.1, None),
        (5.626, 1.54, 1.64),
        (-89.546, 1.28, None),
        (-20.73, 0.8, 1.762),
        (4.852, d15, None),  # 15
        (10.169, 1.8, 1.51823),
        (189.133, d17, None),
        (INF, 0.53, 1.51633),
        (INF, 0.6, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7764439B2/example-7")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
