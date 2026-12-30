"""Zoom projection lens, 12 elements, 332.28 to 537.93 mm, f/3.9 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d23, d25
    1: (18.63, 86.96, 5.0, 390.0541),
    2: (22.45, 39.24, 48.9, 390.0277),
    3: (27.33, 2.59, 80.68, 389.9544),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.30839, 1.51254e-09, -3.23557e-12, 8.35699e-17),
    7: (0.482669, 6.94841e-08, 8.89238e-12, -4.1072e-15),
    23: (2.1527, 3.11381e-08, 1.08856e-12, -2.10636e-17),
}  # fmt: skip


def rows(d6, d12, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (141.662, 6.5, 1.64769),  # 1
        (102.228, 0.04, None),
        (102.234, 30.74, 1.497),
        (-627.594, 0.2, None),
        (103.661, 7.15, 1.48749),  # 5
        (134.867, d6, None),
        (127.896, 4.0, 1.60311),
        (57.906, 25.31, None),
        (-98.662, 4.0, 1.6968),
        (251.551, 1.17, None),  # 10
        (158.777, 9.5, 1.80518),
        (2311.826, d12, None),
        (INF, 1.0, None),
        (220.057, 7.44, 1.62299),
        (1771.463, 11.02, None),  # 15
        (-103.691, 4.5, 1.59551),
        (-138.362, 42.87, None),
        (-1475.218, 4.8, 1.68893),
        (229.497, 4.39, None),
        (810.349, 11.66, 1.48749),  # 20
        (-194.378, 0.2, None),
        (302.259, 16.71, 1.48749),
        (-189.87, d23, None),
        (INF, 15.0, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5600490A/example-2")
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
