"""Zoom lens, 14 elements, 1 to 6.73 mm, f/2.45 to 3.37. Optiland 0.7.1.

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
    1: (0.2, 3.06, 0.28, 1.190324),
    2: (2.06, 1.45, 1.59, 1.252299),
    3: (4.53, 0.4, 3.51, 0.9393134),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (3.97923, 0.0151786, -0.0199898, 0.00262113, -0.00706732),
    11: (-0.49145, -0.00891258, -0.0167061, -0.0127744, 0.00598699),
    15: (-0.468634, -0.0077689, 0.000745369, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d22, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (8.901, 0.24, 1.84666),  # 1
        (5.482, 0.72, 1.603112),
        (78.169, 0.03, None),
        (6.265, 0.43, 1.603112),
        (20.239, d5, None),  # 5
        (8.498, 0.15, 1.772499),
        (1.322, 0.58, None),
        (-14.403, 0.12, 1.712995),
        (2.823, 0.15, None),
        (4.397, 0.43, 1.84666),  # 10
        (-3.57, 0.07, None),
        (-2.099, 0.12, 1.882997),
        (-6.241, d13, None),
        (INF, 0.11, None),
        (1.457, 0.54, 1.7433),  # 15
        (38.45, 0.54, 1.647689),
        (1.354, 0.19, None),
        (7.487, 0.11, 1.60342),
        (1.4, 0.62, 1.43875),
        (-3.12, 0.27, None),  # 20
        (2.491, 0.41, 1.48749),
        (-72.068, d22, None),
        (3.504, 0.38, 1.772499),
        (-6.057, 0.12, 1.84666),
        (51.349, 0.27, None),  # 25
        (INF, 0.32, 1.51633),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6931207B2/example-10")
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
