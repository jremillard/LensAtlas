"""Zoom projection lens, 11 elements, 15.9 to 25.44 mm, f/2.6 to 3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.8  # no value depends on it

POSITIONS = {  # d8, d21, d24
    1: (20.33, 25.0, 0.1249227),
    2: (2.9, 33.68, 0.1499763),
}


def rows(d8, d21, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (59.35138, 6.61506, 1.487489),  # 1
        (389.1105, 0.1, None),
        (33.00573, 1.4, 1.834807),
        (16.68746, 7.522747, None),
        (8414.742, 1.4, 1.834807),  # 5
        (22.17334, 7.227141, None),
        (29.10951, 3.224321, 1.805181),
        (61.82606, d8, None),
        (134.7065, 2.945785, 1.834807),
        (-48.1397, 0.1, None),  # 10
        (22.05425, 2.349194, 1.834),
        (36.56741, 3.343024, None),
        (-27.681, 5.910529, 1.71736),
        (-42.0079, 1.651311, None),
        (33.66178, 2.385555, 1.66672),  # 15
        (-33.6618, 1.4, 1.846663),
        (21.55219, 1.003401, None),
        (-110.303, 1.78602, 1.834807),
        (-36.7997, 0.1, None),
        (-992.391, 2.042137, 1.834807),  # 20
        (-34.8115, d21, None),
        (INF, 1.05, 1.5068),
        (INF, 1.11, None),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US8139293B2/example-1")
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
out["f_1_8"] = focal_length(build(table[0:8]))
out["f_9_21"] = focal_length(build(table[8:21]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
