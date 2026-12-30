"""Zoom lens, 9 elements, 4.4 to 20.9 mm, f/2.8 to 5.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # d3, d9, d14, d16, d20
    1: (0.8, 14.48, 3.11, 1.86, 0.798455),
    2: (7.86, 7.41, 9.3, 1.0, 0.802717),
    3: (12.93, 2.35, 16.47, 1.5, 0.800022),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.0001463, -2.482e-06, 1.498e-07, -6.168e-10),
    10: (0.0, -0.0008598, -2.674e-05, -3.145e-06, 0.0),
    11: (0.0, -9.301e-05, -3.102e-05, -2.318e-06, 0.0),
}  # fmt: skip


def rows(d3, d9, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (24.611, 0.8, 1.84666),  # 1
        (18.847, 2.98, 1.6968),
        (182.273, d3, None),
        (45.828, 0.8, 1.883),
        (5.7, 3.23, None),  # 5
        (-15.339, 1.0, 1.8061),
        (22.643, 0.3, None),
        (16.49, 2.13, 1.84666),
        (-27.433, d9, None),
        (6.689, 2.7, 1.58636),  # 10
        (-11.872, 0.1, None),
        (5.9, 1.52, 1.48749),
        (11.816, 0.8, 1.84666),
        (3.68, d14, None),
        (17.093, 2.29, 1.58913),  # 15
        (-18.244, d16, None),
        (INF, 1.5, 1.51633),
        (INF, 0.8, None),
        (INF, 0.5, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7522349B2/embodiment-4")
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
