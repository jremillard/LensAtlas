"""Zoom lens, 8 elements, 6.88 to 46.28 mm, f/3.3 to 5.67. Optiland 0.7.1.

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

POSITIONS = {  # d3, d7, d15, d17
    1: (0.71, 12.31, 2.3, 5.06),
    2: (7.57, 6.87, 8.77, 3.68),
    3: (13.7, 0.6, 15.01, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.82038e-05, -8.4809e-08, 3.61465e-10, 0.0),
    4: (0.089, 4.60626e-05, 1.28261e-05, -1.58317e-07, 0.0),
    5: (-0.406, -0.000563186, 8.35981e-06, 2.80302e-07, 0.0),
    10: (-0.227, -0.00101015, -2.49056e-05, 0.0, 0.0),
    11: (0.0, 0.00060477, -2.94658e-05, 1.98114e-06, 0.0),
    16: (0.0, 0.000118442, 3.01521e-06, 4.62981e-07, -2e-08),
}  # fmt: skip


def rows(d3, d7, d15, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (21.698, 0.8, 2.0017),  # 1
        (17.688, 4.06, 1.497),
        (-29.133, d3, None),
        (-12.208, 0.9, 1.8061),
        (5.778, 0.98, None),  # 5
        (9.168, 1.9, 1.92286),
        (26.277, d7, None),
        (INF, 0.98, None),
        (INF, -0.1, None),
        (4.6, 3.01, 1.497),  # 10
        (-11.717, 0.2, None),
        (4.992, 1.26, 1.60342),
        (8.287, 0.39, 2.0033),
        (3.23, 0.7, None),
        (INF, d15, None),  # 15
        (24.719, 1.93, 1.7433),
        (-69.248, d17, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, 0.37, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7433132B2/example-1")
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
