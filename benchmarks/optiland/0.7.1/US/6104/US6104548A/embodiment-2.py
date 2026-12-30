"""Zoom lens, 9 elements, 1 to 2.92 mm, f/2.3 to 3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d8, d9, d17, d19
    1: (0.2, 1.59, 1.44, 0.59, 0.5777275),
    2: (1.46, 0.33, 0.67, 1.36, 0.5847784),
    3: (1.5, 0.3, 0.28, 1.75, 0.5795594),
}


def rows(d2, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (3.578, 0.47, 1.51633),  # 1
        (21.337, d2, None),
        (3.688, 0.2, 1.83481),
        (1.006, 0.34, None),
        (-4.683, 0.16, 1.83481),  # 5
        (2.112, 0.18, None),
        (2.046, 0.39, 1.69895),
        (-7.857, d8, None),
        (INF, d9, None),
        (6.793, 0.29, 1.834),  # 10
        (-6.793, 0.03, None),
        (1.171, 0.41, 1.72),
        (13.242, 0.04, None),
        (-9.959, 0.43, 1.84666),
        (0.976, 0.11, None),  # 15
        (3.088, 0.33, 1.83481),
        (-3.088, d17, None),
        (INF, 0.98, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6104548A/embodiment-2")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["fg1"] = focal_length(build(table[0:2]))
out["fg2"] = focal_length(build(table[2:8]))
out["fg3"] = focal_length(build(table[9:17]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
