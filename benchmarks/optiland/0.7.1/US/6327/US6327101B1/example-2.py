"""Endoscope objective with a movable lens for far and near, 2.5483 and 2.4206 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.12  # no value depends on it

POSITIONS = {  # d7, d10
    1: (1.2, 1.757),
    2: (0.29, 2.667),
}


def rows(d7, d10):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (INF, 0.4, 1.883),  # 1
        (1.055, 0.33, None),
        (2.86, 1.3, 1.80518),
        (6.23, 0.06, None),
        (INF, 0.04, None),  # 5
        (INF, 1.1, 1.713),
        (-1.742, d7, None),
        (INF, 1.4, 1.713),
        (-1.901, 0.5, 1.80518),
        (-4.756, d10, None),  # 10
        (INF, 4.8, 1.55919),
        (INF, 0.0, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6327101B1/example-2")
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
out["f_front"] = focal_length(build(table[0:7]))
out["f_back"] = focal_length(build(table[7:10]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
