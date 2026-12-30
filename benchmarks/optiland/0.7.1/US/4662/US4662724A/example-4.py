"""Zoom lens, 15 elements, 70 to 243 mm, f/3.6 to 5.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d16, d26
    1: (1.4, 28.34, 13.95, 39.306143),
    2: (25.16, 15.4, 7.88, 58.322672),
    3: (45.22, 1.16, 6.07, 74.360793),
}


def rows(d5, d11, d16, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (183.309, 1.7, 1.7495),  # 1
        (69.405, 8.5, 1.48749),
        (-615.405, 0.2, None),
        (85.493, 8.0, 1.48749),
        (-343.267, d5, None),  # 5
        (-226.836, 2.33, 1.68893),
        (-94.901, 0.91, 1.80218),
        (46.719, 5.77, None),
        (-36.26, 0.91, 1.58913),
        (69.934, 4.05, 1.90837),  # 10
        (-269.87, d11, None),
        (154.897, 3.8, 1.53172),
        (-89.928, 0.2, None),
        (119.596, 6.8, 1.4645),
        (-45.776, 1.5, 1.79504),  # 15
        (-144.281, d16, None),
        (54.151, 5.0, 1.6172),
        (-234.657, 3.9, None),
        (-374.065, 3.2, 1.4645),
        (-71.582, 1.4, None),  # 20
        (-70.524, 1.6, 1.80518),
        (-251.71, 46.2, None),
        (-23.53, 2.3, 1.713),
        (-41.275, 0.1, None),
        (824.875, 2.8, 1.68893),  # 25
        (-134.245, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4662724A/example-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
