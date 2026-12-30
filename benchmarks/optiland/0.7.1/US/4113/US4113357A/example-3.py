"""Camera lens, 9 elements, 100 mm, f/8. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d16
    1: (22.208, 4.483, 13.50876),
    2: (24.541, 2.15, 13.50876),
}


def rows(d5, d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (44.142, 1.167, 1.5168),  # 1
        (-61.667, 0.033, None),
        (29.157, 1.367, 1.50032),
        (-58.842, 1.167, 1.7495),
        (83.74, d5, None),  # 5
        (INF, 0.8, 1.69895),
        (-14.985, 0.25, 1.5168),
        (15.833, 1.333, None),
        (-18.333, 0.333, 1.61266),
        (39.917, d10, None),  # 10
        (14.333, 2.767, 1.50032),
        (79.515, 18.6, None),
        (-6.995, 0.8, 1.76684),
        (-11.79, 0.067, None),
        (INF, 1.7667, 1.51454),  # 15
        (-11.798, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4113357A/example-3")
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
out["f"] = focal_length(lens)
out["f_a"] = focal_length(build(table[0:5]))
out["f_b"] = focal_length(build(table[5:10]))
out["f_c"] = focal_length(build(table[10:16]))
print(json.dumps(out))
