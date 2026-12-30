"""Endoscope objective with focusing, 5 elements, 1.32 mm, f/8.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 0.062  # no value depends on it

POSITIONS = {  # d4, d6
    1: (0.43, 0.71),
    2: (0.9, 0.24),
}


def rows(d4, d6):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (INF, 0.42, 1.88814),  # 1
        (1.009, 0.56, None),
        (INF, 0.3, 1.52498),
        (INF, d4, None),
        (1.173, 0.52, 1.88814),  # 5
        (1.305, d6, None),
        (INF, 0.15, None),
        (2.787, 0.8, 1.48915),
        (-2.787, 0.9, None),
        (4.922, 1.8, 1.77621),  # 10
        (-1.703, 0.32, 1.9343),
        (-4.834, 0.36, None),
        (INF, 0.4, 1.51564),
        (INF, 0.5, None),
        (INF, 0.9, 1.51825),  # 15
        (INF, 0.7, 1.61379),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8203798B2/example-8")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
