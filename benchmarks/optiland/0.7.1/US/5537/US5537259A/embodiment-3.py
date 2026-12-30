"""Zoom lens, 18 elements, 72.1 to 194.01 mm, f/2.923. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 25
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d17, d22, d34
    1: (8.68, 1.5, 32.17, 13.54, 52.43185),
    2: (25.94, 12.69, 16.61, 0.65, 52.23595),
    3: (32.52, 16.94, 1.44, 4.98, 51.98497),
}


def rows(d6, d10, d17, d22, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (276.573, 2.8, 1.7495),  # 1
        (113.188, 0.31, None),
        (118.7, 9.18, 1.497),
        (-248.684, 0.1, None),
        (79.217, 5.61, 1.497),  # 5
        (189.619, d6, None),
        (58.29, 2.2, 1.84666),
        (48.706, 0.89, None),
        (53.632, 8.16, 1.48749),
        (1473.054, d10, None),  # 10
        (-456.797, 1.4, 1.804),
        (35.948, 5.74, None),
        (-77.752, 1.4, 1.48749),
        (38.943, 4.96, 1.84666),
        (458.71, 2.51, None),  # 15
        (-68.075, 1.4, 1.72916),
        (-1027.347, d17, None),
        (226.746, 3.51, 1.6968),
        (-104.46, 0.15, None),
        (-255.232, 4.86, 1.497),  # 20
        (-42.121, 1.45, 1.834),
        (-84.183, d22, None),
        (56.799, 4.04, 1.804),
        (117.472, 3.14, None),
        (INF, 0.23, None),  # 25
        (33.786, 6.02, 1.497),
        (647.995, 5.02, 1.62004),
        (30.401, 26.69, None),
        (140.183, 5.85, 1.51742),
        (-75.171, 13.54, None),  # 30
        (-39.511, 1.8, 1.834),
        (-87.264, 0.15, None),
        (110.673, 3.51, 1.7432),
        (-540.841, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5537259A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
