"""Zoom lens, 7 elements, 7.9 to 22.8 mm, f/2.88 to 5.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d10, d13, d15
    1: (16.03, 5.74, 1.87, 1.494164),
    2: (2.85, 6.11, 9.02, 1.514036),
    3: (1.54, 6.18, 11.08, 1.538767),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.63008, 0.00121282, -1.64397e-05, 3.12136e-07, -2.90239e-09),
    6: (-1.91705, -0.000112797, -2.09017e-06, -4.86205e-07, 1.33694e-08),
    11: (0.0, -0.000367767, -0.000146352, 2.15093e-05, -1.4621e-06),
}  # fmt: skip


def rows(d4, d10, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (63.389, 1.6, 1.882997),  # 1
        (6.039, 1.44, None),
        (9.501, 2.0, 1.84666),
        (26.526, d4, None),
        (INF, 0.8, None),  # 5
        (10.55, 1.82, 1.80238),
        (133.792, 1.51, 1.92286),
        (14.577, 0.48, None),
        (8.396, 2.35, 1.48749),
        (-9.786, d10, None),  # 10
        (-6.069, 2.0, 1.68378),
        (-3.987, 0.9, 1.834807),
        (-11.791, d13, None),
        (INF, 2.5, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7589906B2/example-3")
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
