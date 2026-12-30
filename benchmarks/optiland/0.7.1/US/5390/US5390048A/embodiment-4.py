"""Projection lens, 9 elements, 59.661 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 859.8965  # of the object

ROWS = [  # radius, thickness, index
    (145.383, 9.0, 1.51825),  # 1
    (1845.534, 0.2, None),
    (93.695, 3.0, 1.59143),
    (47.121, 14.7, None),
    (113.826, 3.0, 1.6966),  # 5
    (47.82, 45.0, None),
    (256.091, 2.0, 1.6966),
    (23.674, 7.5, 1.62408),
    (259.917, 64.17, None),
    (-159.699, 2.0, 1.79192),  # 10
    (165.767, 7.6, 1.51825),
    (-75.809, 0.3, None),
    (-285.46, 6.7, 1.48915),
    (-98.567, 0.2, None),
    (281.125, 8.5, 1.51825),  # 15
    (-91.824, 170.3196, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5390048A/embodiment-4")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
