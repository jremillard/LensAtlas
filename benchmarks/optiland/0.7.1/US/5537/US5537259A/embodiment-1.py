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
    1: (8.78, 1.64, 30.32, 14.7, 52.50279),
    2: (26.15, 12.89, 15.72, 0.69, 52.498),
    3: (32.85, 17.23, 1.32, 4.05, 52.48466),
}


def rows(d6, d10, d17, d22, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (311.919, 2.8, 1.7495),  # 1
        (118.63, 0.42, None),
        (128.135, 8.68, 1.497),
        (-263.474, 0.1, None),
        (79.501, 5.72, 1.497),  # 5
        (203.191, d6, None),
        (54.391, 2.2, 1.84666),
        (45.859, 1.13, None),
        (51.927, 8.55, 1.48749),
        (5099.296, d10, None),  # 10
        (-488.6, 1.4, 1.804),
        (35.39, 5.88, None),
        (-78.125, 1.4, 1.48749),
        (38.137, 4.97, 1.84666),
        (417.478, 2.65, None),  # 15
        (-66.802, 1.4, 1.72916),
        (-3362.971, d17, None),
        (247.12, 3.49, 1.6968),
        (-99.902, 0.15, None),
        (-189.999, 4.77, 1.497),  # 20
        (-40.553, 1.45, 1.834),
        (-76.277, d22, None),
        (58.421, 3.53, 1.804),
        (133.262, 3.0, None),
        (INF, 0.24, None),  # 25
        (34.132, 6.35, 1.497),
        (2256.763, 3.72, 1.62004),
        (31.519, 28.17, None),
        (132.947, 5.9, 1.51742),
        (-77.546, 13.94, None),  # 30
        (-39.485, 1.8, 1.834),
        (-95.683, 0.15, None),
        (147.644, 3.62, 1.7432),
        (-205.762, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5537259A/embodiment-1")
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
