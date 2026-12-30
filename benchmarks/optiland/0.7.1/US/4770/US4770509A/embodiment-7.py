"""Zoom lens, 8 elements, 36 to 68.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15
    1: (32.449, 44.069065),
    2: (12.293, 54.467346),
    3: (0.666, 65.929842),
}


def rows(d6, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (41.184, 2.2, 1.78797),  # 1
        (22.261, 8.6, None),
        (-149.671, 1.4, 1.79631),
        (47.868, 2.12, None),
        (38.994, 4.5, 1.79504),  # 5
        (769.489, d6, None),
        (39.513, 3.2, 1.78797),
        (1084.914, 0.0, None),
        (24.621, 7.047, 1.6516),
        (900.0, 1.5, 1.86074),  # 10
        (65.977, 3.798, None),
        (-122.759, 2.59, 1.80458),
        (19.809, 2.969, None),
        (50.558, 3.2, 1.6727),
        (-36.663, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4770509A/embodiment-7")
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
