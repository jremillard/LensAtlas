"""Zoom lens, 9 elements, 1 to 3.98 mm, f/2.3 to 3.6. Optiland 0.7.1.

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
    1: (0.24, 2.68, 2.2, 0.71, 0.682912),
    2: (2.58, 0.34, 0.95, 1.96, 0.6673211),
    3: (2.54, 0.38, 0.31, 2.61, 0.6480661),
}


def rows(d2, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (5.381, 0.99, 1.51633),  # 1
        (39.933, d2, None),
        (3.995, 0.24, 1.7725),
        (1.317, 0.73, None),
        (-6.892, 0.19, 1.804),  # 5
        (2.434, 0.23, None),
        (2.412, 0.53, 1.69895),
        (47.272, d8, None),
        (INF, d9, None),
        (7.011, 0.32, 1.804),  # 10
        (-7.011, 0.04, None),
        (1.44, 0.62, 1.6968),
        (5.617, 0.08, None),
        (-9.201, 0.24, 1.84666),
        (1.364, 0.14, None),  # 15
        (5.547, 0.55, 1.834),
        (-2.806, d17, None),
        (INF, 1.19, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6104548A/embodiment-4")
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
