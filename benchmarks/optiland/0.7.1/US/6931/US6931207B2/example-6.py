"""Zoom lens, 14 elements, 1 to 6.76 mm, f/2.45 to 3.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d22, d27
    1: (0.2, 2.96, 0.41, 1.1139),
    2: (2.0, 1.4, 1.71, 1.177084),
    3: (4.46, 0.35, 3.64, 0.8595957),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-2.36901, 0.0248109, -0.00968342, 0.00345879, -0.0121645),
    11: (1.26563, 0.000466823, -0.00596445, -0.0103149, -0.00144692),
    15: (-0.468634, -0.00776053, 0.000744031, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d22, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (8.373, 0.24, 1.84666),  # 1
        (5.321, 0.72, 1.603112),
        (60.225, 0.03, None),
        (6.229, 0.43, 1.603112),
        (19.667, d5, None),  # 5
        (8.261, 0.15, 1.772499),
        (1.31, 0.62, None),
        (-7.767, 0.12, 1.712995),
        (2.874, 0.18, None),
        (4.28, 0.43, 1.84666),  # 10
        (-3.407, 0.06, None),
        (-2.237, 0.12, 1.882997),
        (-7.136, d13, None),
        (INF, 0.11, None),
        (1.448, 0.54, 1.7433),  # 15
        (-22.067, 0.54, 1.647689),
        (1.292, 0.19, None),
        (10.762, 0.11, 1.60342),
        (1.382, 0.62, 1.496999),
        (-3.599, 0.27, None),  # 20
        (2.462, 0.41, 1.43387),
        (-19.831, d22, None),
        (3.293, 0.38, 1.77249),
        (-11.26, 0.12, 1.84666),
        (32.531, 0.27, None),  # 25
        (INF, 0.32, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6931207B2/example-6")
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
