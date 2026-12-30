"""Zoom lens, 12 elements, 4.8 to 47.99 mm, f/1.85 to 2.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d13, d20, d23, d25
    1: (0.6, 15.56, 3.51, 3.62, 1.988239),
    2: (7.99, 8.17, 1.76, 5.38, 1.980592),
    3: (15.37, 0.79, 6.21, 0.93, 1.992886),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-1.06835, 5.1448e-05, 3.21192e-07, 4.22231e-09, -2.91408e-10),
}  # fmt: skip


def rows(d5, d13, d20, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (44.565, 1.1, 1.84666),  # 1
        (20.908, 4.4, 1.60311),
        (-172.605, 0.18, None),
        (18.059, 2.65, 1.7725),
        (50.525, d5, None),  # 5
        (25.959, 0.6, 2.095),
        (6.354, 2.15, None),
        (-12.433, 0.65, 1.65844),
        (14.645, 1.0, None),
        (13.771, 2.25, 1.80518),  # 10
        (-10.342, 0.08, None),
        (-9.193, 0.65, 1.7725),
        (-327.886, d13, None),
        (7.636, 2.35, 1.6935),
        (-90.047, 1.26, None),  # 15
        (INF, 2.2, None),
        (44.405, 0.65, 1.84666),
        (6.208, 0.6, None),
        (18.775, 1.3, 1.60311),
        (-39.915, d20, None),  # 20
        (9.078, 2.7, 1.72),
        (-10.476, 0.55, 1.84666),
        (-42.769, d23, None),
        (INF, 2.4, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7515353B2/embodiment-4")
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
