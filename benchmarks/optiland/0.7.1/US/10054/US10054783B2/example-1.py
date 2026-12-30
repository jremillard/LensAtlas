"""Endoscope objective with a variable direction of view, 5 elements, 1 mm, f/4.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.415, 1.883),  # 1
    (INF, 0.415, 1.883),
    (INF, 0.05, None),
    (INF, 0.277, 1.883),
    (INF, 0.277, 1.883),  # 5
    (INF, 0.025, None),
    (INF, 0.025, None),
    (INF, 0.277, 1.883),
    (INF, 0.277, 1.883),
    (INF, 0.116, None),  # 10
    (-0.652, 0.126, 1.518),
    (INF, 0.277, 1.883),
    (-0.983, 0.015, None),
    (3.984, 0.252, 1.883),
    (-3.162, 0.015, None),  # 15
    (1.166, 0.352, 1.693),
    (-2.585, 0.126, 1.959),
    (1.622, 0.338, None),
    (INF, 0.252, 1.516),
    (INF, 0.352, 1.614),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10054783B2/example-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
