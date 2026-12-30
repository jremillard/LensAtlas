"""Zoom lens, 18 elements, 72.1 to 193.26 mm, f/2.923. Optiland 0.7.1.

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

POSITIONS = {  # d6, d10, d17, d22, d35
    1: (11.32, 1.5, 25.22, 17.25, 51.05987),
    2: (25.51, 15.65, 12.92, 1.21, 51.06416),
    3: (30.81, 20.94, 1.17, 2.37, 51.07377),
}


def rows(d6, d10, d17, d22, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (110.141, 2.5, 1.84666),  # 1
        (87.208, 0.69, None),
        (95.385, 8.75, 1.497),
        (-590.187, 0.1, None),
        (82.563, 3.72, 1.497),  # 5
        (127.384, d6, None),
        (71.16, 1.6, 1.84666),
        (56.304, 0.55, None),
        (60.948, 6.52, 1.55232),
        (593.939, d10, None),  # 10
        (-592.481, 1.4, 1.883),
        (35.493, 5.6, None),
        (-65.813, 1.4, 1.497),
        (38.705, 5.23, 1.84666),
        (-796.747, 2.24, None),  # 15
        (-61.323, 1.4, 1.713),
        (-1138.043, d17, None),
        (199.355, 3.67, 1.63854),
        (-103.069, 0.15, None),
        (-908.853, 5.79, 1.497),  # 20
        (-39.561, 1.4, 1.85026),
        (-73.502, d22, None),
        (89.528, 2.91, 1.783),
        (273.169, 2.0, None),
        (INF, 0.5, None),  # 25
        (41.342, 8.6, 1.497),
        (-657.295, 0.58, None),
        (-280.406, 5.3, 1.65446),
        (42.786, 25.54, None),
        (155.211, 5.7, 1.61272),  # 30
        (-66.167, 18.25, None),
        (-39.523, 1.8, 1.83403),
        (-94.718, 0.42, None),
        (96.052, 2.86, 1.863),
        (363.586, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5537259A/embodiment-4")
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
