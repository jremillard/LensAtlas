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
    1: (22.682, 0.989, 39.405145),
    2: (9.949, 4.848, 45.239122),
    3: (0.66, 10.288, 53.484375),
}


def rows(d6, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (32.574, 1.88, 1.6968),  # 1
        (17.315, 7.5, None),
        (-142.417, 1.84, 1.6968),
        (145.938, 0.46, None),
        (23.437, 2.97, 1.76182),  # 5
        (31.219, d6, None),
        (24.748, 2.99, 1.713),
        (-712.429, 1.98, None),
        (17.213, 3.1, 1.713),
        (32.004, 0.97, None),  # 10
        (-379.221, 3.0, 1.80518),
        (15.163, 3.06, None),
        (156.379, 2.67, 1.68893),
        (-36.529, d14, None),
        (36.62, 2.09, 1.5168),  # 15
        (52.1, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4733952A/embodiment-3")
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
