"""Zoom lens, 8 elements, 6.88 to 46.29 mm, f/3.3 to 5.64. Optiland 0.7.1.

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
    1: (0.68, 12.42, 2.28, 5.03),
    2: (7.52, 6.96, 8.77, 3.69),
    3: (13.7, 0.69, 14.93, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.92559e-05, -6.29929e-08, 2.03948e-10, 0.0),
    4: (0.089, 0.000203912, 1.0118e-05, -1.28824e-07, 0.0),
    5: (-0.406, -0.00038031, 1.04953e-05, 2.2914e-07, 0.0),
    10: (-0.227, -0.00105417, -2.31881e-05, 0.0, 0.0),
    11: (0.0, 0.000650102, -2.65162e-05, 1.92181e-06, 0.0),
    16: (0.0, 0.000147469, -1.30252e-06, 6.46852e-07, -2e-08),
}  # fmt: skip


def rows(d3, d7, d15, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (22.538, 0.8, 2.0017),  # 1
        (18.176, 4.07, 1.497),
        (-27.449, d3, None),
        (-11.281, 0.9, 1.8061),
        (6.54, 0.99, None),  # 5
        (10.399, 1.88, 2.10227),
        (22.503, d7, None),
        (INF, 0.98, None),
        (INF, -0.1, None),
        (4.505, 3.06, 1.497),  # 10
        (-11.895, 0.22, None),
        (5.146, 1.18, 1.60342),
        (7.646, 0.39, 2.0033),
        (3.245, 0.7, None),
        (INF, d15, None),  # 15
        (24.762, 2.06, 1.7433),
        (-66.758, d17, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, 0.37, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7433132B2/example-3")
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
