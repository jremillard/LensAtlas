"""Zoom lens, 11 elements, 4.75 to 31.9 mm, f/2.76 to 5.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.24  # no value depends on it

POSITIONS = {  # d3, d10, d18, d20, d22
    1: (0.4, 16.25, 3.74, 1.4, 2.309276),
    2: (10.45, 4.31, 6.22, 4.74, 2.343561),
    3: (16.83, 1.78, 17.57, 2.17, 2.417216),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (8.48623, -5.26102e-05, 2.18271e-07, -4.17485e-08),
    12: (3.33879, -0.000677299, -6.26025e-06, -5.51804e-07),
}  # fmt: skip


def rows(d3, d10, d18, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (25.549, 1.3, 1.84666),  # 1
        (16.876, 5.2, 1.772499),
        (117.826, d3, None),
        (28.203, 0.9, 1.882997),
        (6.613, 3.51, None),  # 5
        (-33.688, 0.7, 1.834807),
        (10.601, 1.0, 1.6252),
        (19.81, 0.88, None),
        (12.014, 1.6, 1.92286),
        (28.372, d10, None),  # 10
        (INF, 0.65, None),
        (10.488, 2.0, 1.583126),
        (-17.387, 0.2, None),
        (4.745, 1.9, 1.603112),
        (9.91, 0.6, 1.84666),  # 15
        (3.784, 1.0, None),
        (-34.112, 1.2, 1.48749),
        (-18.87, d18, None),
        (11.192, 2.2, 1.58913),
        (248.925, d20, None),  # 20
        (INF, 1.2, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7525737B2/embodiment-4")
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
