"""Zoom projection lens, 11 elements, 15.9 to 25.44 mm, f/2.42 to 3.05. Optiland 0.7.1.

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
    1: (20.33, 25.0, 0.1052017),
    2: (2.9, 33.679, 0.12615),
}


def rows(d8, d21, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (62.13122, 6.61506, 1.496999),  # 1
        (416.8309, 0.1, None),
        (31.41843, 1.4, 1.834807),
        (16.35052, 7.522747, None),
        (-1595.621, 1.4, 1.834807),  # 5
        (22.45833, 7.227141, None),
        (29.05183, 3.224321, 1.805181),
        (61.69639, d8, None),
        (127.0945, 2.945785, 1.834807),
        (-49.31761, 0.1, None),  # 10
        (21.98249, 2.349194, 1.834),
        (36.48197, 3.343024, None),
        (-27.82465, 5.910529, 1.71736),
        (-42.33013, 1.651311, None),
        (34.3971, 2.385555, 1.66672),  # 15
        (-34.3971, 1.4, 1.846663),
        (21.61163, 1.003401, None),
        (-102.2005, 1.78602, 1.834807),
        (-35.74867, 0.1, None),
        (2181.171, 2.042137, 1.834807),  # 20
        (-36.47281, d21, None),
        (INF, 1.05, 1.5068),
        (INF, 1.11, None),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US8139293B2/example-3")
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
