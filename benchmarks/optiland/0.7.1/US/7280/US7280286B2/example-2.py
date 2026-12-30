"""Zoom lens, 16 elements, 18.5 to 131 mm, f/3.4 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.92  # no value depends on it

POSITIONS = {  # d5, d14, d19, d22, d28
    1: (2.33, 21.84, 2.0, 12.61, 38.00115),
    2: (22.88, 9.49, 9.32, 5.29, 54.751988),
    3: (43.72, 2.5, 13.16, 1.44, 67.32214),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.7957e-05, -5.4872e-08, 4.0497e-11, 1.5604e-13),
}  # fmt: skip


def rows(d5, d14, d19, d22, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (145.7445, 1.8, 1.79504),  # 1
        (54.8901, 8.5, 1.5168),
        (-351.9146, 0.1, None),
        (51.1752, 5.0, 1.62041),
        (265.7581, d5, None),  # 5
        (465.5981, 0.05, 1.55389),
        (202.4604, 1.2, 1.7725),
        (13.0304, 5.16, None),
        (-44.9502, 0.9, 1.7725),
        (28.6849, 0.1, None),  # 10
        (23.2925, 4.3, 1.80518),
        (-48.8852, 0.82, None),
        (-24.6443, 0.8, 1.7725),
        (-58.908, d14, None),
        (30.748, 2.8, 1.497),  # 15
        (-28.0738, 0.1, None),
        (25.354, 3.2, 1.5168),
        (-20.5151, 0.8, 1.8044),
        (178.1239, d19, None),
        (-41.2566, 0.8, 1.7725),  # 20
        (25.9668, 2.6, 1.71736),
        (240.8079, d22, None),
        (-537.9133, 4.4, 1.497),
        (-19.7323, 0.1, None),
        (57.5672, 4.0, 1.62041),  # 25
        (-70.8073, 2.22, None),
        (-21.8481, 1.1, 1.80518),
        (-44.0583, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7280286B2/example-2")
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
