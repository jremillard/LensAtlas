"""Zoom projection lens, 11 elements, 16.76 to 26.73 mm, f/2.23 to 3.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.84  # no value depends on it

POSITIONS = {  # d9, d13, d21, d23
    1: (21.35, 0.5, 33.5, -0.4606168),
    2: (11.38, 1.96, 38.91, -0.5617097),
    3: (3.51, 4.14, 45.24, -0.710524),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11
    14: (-279.7129675, 0.0012317539, -0.001345243, 0.00043164533, -5.7319367e-05, 1.5078908e-06, 3.7941071e-07, -2.4323454e-08, -1.4471165e-09, 1.2155892e-10),
    15: (-646.2737754, 0.001190418, -0.0014018855, 0.0004650623, -5.6097833e-05, 1.4859077e-07, 3.9858107e-07, 1.6914337e-08, -6.8339868e-09, 3.3050449e-10),
}  # fmt: skip


def rows(d9, d13, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (72.372, 5.25, 1.51633),  # 1
        (873.148, 0.5, None),
        (43.676, 1.7, 1.6516),
        (19.977, 5.51, None),
        (109.312, 1.4, 1.744),  # 5
        (21.43, 4.18, None),
        (346.618, 3.25, 1.80518),
        (-56.143, 1.3, 1.58913),
        (46.751, d9, None),
        (60.836, 3.18, 1.7725),  # 10
        (-113.865, 25.28, None),
        (35.376, 3.94, 1.58913),
        (-33.933, d13, None),
        (-43.257, 1.5, 1.68893),
        (-52.66, 1.67, None),  # 15
        (-22.77, 1.2, 1.78472),
        (89.207, 1.62, None),
        (703.257, 2.72, 1.51633),
        (-48.434, 0.2, None),
        (-114.971, 4.41, 1.58144),  # 20
        (-18.785, d21, None),
        (INF, 3.0, None),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7529036B2/example-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
