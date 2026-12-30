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
    1: (8.69, 1.57, 30.32, 13.86, 52.49937),
    2: (26.1, 12.05, 15.57, 0.71, 52.50687),
    3: (32.84, 16.1, 0.97, 4.52, 52.52508),
}


def rows(d6, d10, d17, d22, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (355.855, 2.8, 1.7495),  # 1
        (121.211, 0.42, None),
        (131.256, 8.62, 1.497),
        (-259.209, 0.1, None),
        (80.584, 6.01, 1.497),  # 5
        (234.8, d6, None),
        (51.45, 2.2, 1.84666),
        (43.769, 1.28, None),
        (49.946, 8.87, 1.48749),
        (12148.909, d10, None),  # 10
        (-600.368, 1.4, 1.804),
        (34.801, 5.98, None),
        (-75.966, 1.4, 1.48749),
        (37.777, 4.97, 1.84666),
        (413.301, 2.64, None),  # 15
        (-66.4, 1.4, 1.72916),
        (3021.469, d17, None),
        (230.258, 3.51, 1.6968),
        (-98.917, 0.15, None),
        (-172.378, 4.66, 1.497),  # 20
        (-40.226, 1.45, 1.834),
        (-76.185, d22, None),
        (57.653, 3.73, 1.804),
        (128.671, 3.05, None),
        (INF, 0.34, None),  # 25
        (33.882, 6.26, 1.497),
        (1455.342, 3.99, 1.62004),
        (31.129, 26.85, None),
        (117.922, 5.91, 1.51742),
        (-81.244, 14.02, None),  # 30
        (-38.692, 1.8, 1.834),
        (-102.301, 0.15, None),
        (183.092, 3.91, 1.7432),
        (-129.948, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5537259A/embodiment-6")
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
