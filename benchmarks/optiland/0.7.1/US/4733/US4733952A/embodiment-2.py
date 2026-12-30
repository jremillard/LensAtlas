"""Zoom lens, 8 elements, 36 to 68 mm, f/3.4 to 4.7. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14, d16
    1: (21.883, 2.316, 38.888743),
    2: (9.627, 6.795, 43.366293),
    3: (0.709, 12.966, 49.538134),
}


def rows(d6, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (31.787, 1.89, 1.6968),  # 1
        (16.701, 7.63, None),
        (-157.703, 1.79, 1.6968),
        (129.564, 0.12, None),
        (22.286, 2.93, 1.76182),  # 5
        (29.384, d6, None),
        (22.514, 2.93, 1.713),
        (-2304.96, 1.91, None),
        (16.038, 2.7, 1.713),
        (29.888, 0.99, None),  # 10
        (-931.298, 1.92, 1.80518),
        (14.017, 3.2, None),
        (72.13, 2.43, 1.68893),
        (-39.472, d14, None),
        (157.016, 2.23, 1.5168),  # 15
        (184.245, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4733952A/embodiment-2")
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
