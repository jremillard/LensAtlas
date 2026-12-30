"""Telephoto lens, 9 elements, 97.67 to 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d16
    1: (18.1, 28.04, 31.58844),
    2: (20.07, 24.24, 33.4155),
    3: (23.83, 16.61, 37.11312),
}


def rows(d8, d11, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (55.137, 10.0, 1.497),  # 1
        (-349.044, 0.094, None),
        (46.911, 6.54, 1.617),
        (157.291, 2.9, None),
        (-1163.011, 2.86, 1.65412),  # 5
        (32.019, 2.83, None),
        (38.354, 5.56, 1.497),
        (100.488, d8, None),
        (468.523, 4.33, 1.72151),
        (-51.635, 1.67, 1.52682),  # 10
        (27.53, d11, None),
        (52.521, 4.06, 1.788),
        (-44.409, 1.58, None),
        (-39.585, 1.39, 1.60342),
        (19.976, 3.89, 1.6779),  # 15
        (128.936, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4609263A/embodiment-1")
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
out["f_middle"] = focal_length(build(table[8:11]))
out["f_rear"] = focal_length(build(table[11:16]))
print(json.dumps(out))
