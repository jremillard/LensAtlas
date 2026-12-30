"""Zoom lens, 15 elements, 11.5 to 69 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.59  # no value depends on it

POSITIONS = {  # d5, d10, d12, d26
    1: (1.96, 32.71, 3.42, 16.54),
    2: (20.04, 12.06, 5.99, 16.54),
    3: (31.05, 4.0, 3.05, 16.54),
}


def rows(d5, d10, d12, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (82.283, 1.3, 1.80518),  # 1
        (41.208, 11.7, 1.713),
        (-395.394, 0.1, None),
        (42.755, 5.7, 1.5168),
        (92.175, d5, None),  # 5
        (122.416, 1.0, 1.74443),
        (15.859, 6.5, None),
        (-20.06, 1.0, 1.60311),
        (22.337, 3.5, 1.80518),
        (-6704.737, d10, None),  # 10
        (-21.619, 1.0, 1.60311),
        (-189.609, d12, None),
        (-42.947, 3.9, 1.713),
        (-22.593, 0.1, None),
        (158.92, 9.0, 1.56384),  # 15
        (-21.084, 1.0, 1.74),
        (-46.347, 0.2, None),
        (44.489, 3.8, 1.74),
        (362.562, 1.8, None),
        (INF, 10.0, 1.57501),  # 20
        (INF, 25.1, None),
        (144.303, 1.0, 1.74),
        (17.591, 6.0, 1.56384),
        (-52.016, 0.2, None),
        (19.77, 4.0, 1.5168),  # 25
        (136.874, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4437733A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg1"] = focal_length(build(table[0:5]))
out["fg2"] = focal_length(build(table[5:10]))
out["fg3"] = focal_length(build(table[10:12]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
