"""Zoom lens, 14 elements, 1 to 15.56 mm, f/1.45 to 2.35. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d21, d34
    1: (0.17, 7.43, 2.16, 0.302386),
    2: (6.17, 1.43, 1.22, 1.241089),
    3: (7.32, 0.28, 2.2, 0.272263),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    26: (-8.511, 0.001358, -0.0003565, 0.0003843, -4.533e-05),
}  # fmt: skip


def rows(d5, d13, d21, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (16.744, 0.34, 1.84666),  # 1
        (8.08, 1.04, 1.603112),
        (-52.675, 0.04, None),
        (6.788, 0.65, 1.712995),
        (16.145, d5, None),  # 5
        (11.275, 0.16, 1.882997),
        (1.652, 0.69, None),
        (-4.456, 0.14, 1.882997),
        (23.809, 0.11, None),
        (3.944, 0.5, 1.84666),  # 10
        (-6.752, 0.01, None),
        (-6.014, 0.12, 1.774299),
        (22.181, d13, None),
        (INF, 0.35, None),
        (-75.499, 0.16, 1.603112),  # 15
        (3.992, 0.42, None),
        (-11.584, 0.32, 1.60342),
        (-5.605, 0.04, None),
        (4.523, 1.06, 1.60342),
        (-4.495, 0.16, 1.834807),  # 20
        (-12.558, d21, None),
        (3.954, 0.87, 1.48749),
        (-13.219, 0.04, None),
        (7.326, 0.16, 1.84666),
        (2.531, 1.06, 1.48749),  # 25
        (-6.095, 0.35, None),
        (INF, 0.35, 1.51633),
        (INF, 0.53, None),
        (INF, 0.14, 1.55),
        (INF, 0.28, 1.52),  # 30
        (INF, 3.54, 1.58913),
        (INF, 0.1, 1.55),
        (INF, 0.14, 1.51633),
        (INF, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6178049B1/example-12")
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
