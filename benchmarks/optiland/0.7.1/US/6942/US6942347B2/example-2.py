"""Zoom projection lens for three panels, 28.7-37.3 mm, F/1.7-2, table 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12, d14, d17, d22
    1: (13.03, 7.11, 0.83, 5.97, 0.5),
    2: (5.92, 7.02, 1.12, 6.88, 6.48),
    3: (0.57, 7.35, 1.54, 6.73, 11.25),
}


def rows(d8, d12, d14, d17, d22):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (194.071, 4.44, 1.51633),  # 1
        (-105.327, 0.2, None),
        (129.897, 1.6, 1.48749),
        (29.079, 8.17, None),
        (-38.113, 1.35, 1.51633),  # 5
        (38.112, 8.84, None),
        (100.654, 2.77, 1.834),
        (-249.951, d8, None),
        (57.764, 4.84, 1.79952),
        (-49.11, 0.4, None),  # 10
        (-41.778, 1.1, 1.84666),
        (-109.085, d12, None),
        (35.219, 6.48, 1.6968),
        (-75.545, d14, None),
        (INF, 3.04, None),  # 15
        (-62.942, 0.95, 1.51742),
        (21.172, d17, None),
        (-18.322, 1.2, 1.74077),
        (36.168, 5.7, 1.60311),
        (-23.922, 0.2, None),  # 20
        (-73.979, 2.55, 1.834),
        (-33.617, d22, None),
        (52.999, 3.68, 1.7859),
        (1634.404, 2.5, None),
        (INF, 35.0, 1.51633),  # 25
        (INF, 0.2, None),
        (73.458, 2.5, 1.834),
        (INF, 5.834999, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6942347B2/example-2")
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
