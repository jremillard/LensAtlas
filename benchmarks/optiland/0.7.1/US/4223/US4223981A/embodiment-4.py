"""Zoom lens, 12 elements, 80 to 200 mm, f/4.5. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d21
    1: (4.621, 32.186, 16.079, 42.61803),
    2: (29.605, 20.238, 3.043, 41.371647),
    3: (45.406, 1.346, 6.134, 38.358138),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (104.89, 1.65, 1.7552),  # 1
        (59.03, 6.85, 1.61375),
        (-1109.13, 0.12, None),
        (144.5, 4.0, 1.5168),
        (1017.259, d5, None),  # 5
        (-280.0, 3.4, 1.7552),
        (-39.06, 0.9, 1.5168),
        (52.03, 4.1, None),
        (-39.5, 1.1, 1.58913),
        (126.63, d10, None),  # 10
        (171.444, 4.15, 1.62041),
        (-32.52, 0.9, 1.7552),
        (-67.311, d13, None),
        (38.04, 5.3, 1.5168),
        (795.392, 1.0, None),  # 15
        (-165.9, 2.0, 1.7495),
        (-1158.259, 55.8, None),
        (-23.2, 2.4, 1.713),
        (-37.916, 0.2, None),
        (67.838, 5.3, 1.51823),  # 20
        (-166.027, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4223981A/embodiment-4")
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
