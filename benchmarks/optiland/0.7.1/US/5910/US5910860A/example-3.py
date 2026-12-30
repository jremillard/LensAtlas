"""Zoom lens, 10 elements, 6 to 12 mm, f/2.8 to 3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.3  # no value depends on it

POSITIONS = {  # d8, d9, d18, d20
    1: (11.58, 6.53, 1.0, -0.001154869),
    2: (5.25, 4.62, 2.92, -0.01069885),
    3: (2.15, 1.94, 5.6, -0.01160433),
}


def rows(d8, d9, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (15.441, 4.2, 1.48749),  # 1
        (907.066, 1.1, None),
        (38.132, 1.0, 1.816),
        (6.019, 2.39, None),
        (-1691.96, 0.9, 1.7725),  # 5
        (15.728, 0.99, None),
        (10.3, 2.2, 1.84666),
        (21.944, d8, None),
        (INF, d9, None),
        (31.076, 1.95, 1.804),  # 10
        (-20.705, 0.1, None),
        (9.059, 3.99, 1.61772),
        (-10.508, 5.02, 1.80518),
        (6.552, 1.42, None),
        (-49.412, 2.19, 1.816),  # 15
        (-15.867, 0.4, None),
        (10.277, 2.21, 1.7725),
        (39.241, d18, None),
        (INF, 5.0, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5910860A/example-3")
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
out["fg1"] = focal_length(build(table[0:8]))
out["fg2"] = focal_length(build(table[9:18]))
out["fe1"] = focal_length(build(table[0:2]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["ex_1"] = None  # this program cannot calculate it
out["ex_2"] = None  # this program cannot calculate it
out["ex_3"] = None  # this program cannot calculate it
print(json.dumps(out))
