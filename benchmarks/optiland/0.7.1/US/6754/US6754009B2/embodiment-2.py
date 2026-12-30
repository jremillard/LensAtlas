"""Zoom lens, 11 elements, 2.58 to 24.85 mm, f/1.85 to 2.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.13  # no value depends on it

POSITIONS = {  # d5, d10, d15, d18, d20
    1: (0.48, 10.59, 3.48, 2.0, 0.429568),
    2: (6.17, 4.9, 1.86, 3.62, 0.430983),
    3: (9.59, 1.48, 2.78, 2.7, 0.4326098),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-4.93661, -0.00526492, 9.96493e-05, 3.82e-05, -1.02467e-05, 3.52663e-07),
    12: (-2.61918, 0.00488872, -0.000153963, 1.2613e-05, 1.15105e-06, -1.09076e-08),
    13: (906.059, 0.00169227, 1.92867e-05, 2.23869e-05, -2.39673e-07, 2.54864e-07),
    16: (-13.3896, 0.00763907, -0.000282305, -0.000280274, 7.62791e-05, -6.14683e-06),
}  # fmt: skip


def rows(d5, d10, d15, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (31.508, 0.95, 1.84666),  # 1
        (14.082, 4.96, 1.696797),
        (-130.554, 0.15, None),
        (11.869, 2.35, 1.696797),
        (30.458, d5, None),  # 5
        (29.599, 0.5, 1.882997),
        (3.514, 1.65, None),
        (-4.666, 0.5, 1.743997),
        (4.208, 2.04, 1.84666),
        (-21.18, d10, None),  # 10
        (INF, 0.9, None),
        (3.835, 2.4, 1.583126),
        (-205.544, 0.13, None),
        (5.533, 0.55, 1.84666),
        (3.395, d15, None),  # 15
        (5.623, 2.35, 1.583126),
        (-4.457, 0.5, 1.84666),
        (-11.017, d18, None),
        (INF, 2.81, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6754009B2/embodiment-2")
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
