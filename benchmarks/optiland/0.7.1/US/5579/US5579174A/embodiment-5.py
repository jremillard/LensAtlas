"""Endoscope objective, 4 elements, 1.19 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.059  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.883),  # 1
    (0.953, 0.11, None),
    (INF, 0.05, None),
    (-4.46, 0.51, 1.72916),
    (-0.503, 0.11, None),  # 5
    (3.226, 0.3, 1.80518),
    (0.752, 0.7, 1.58913),
    (2.017, 0.28, None),
    (INF, 0.6, 1.53),
    (INF, 0.4, 1.54),  # 10
    (INF, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5579174A/embodiment-5")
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
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 8, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[7:-1])
print(json.dumps(out))
