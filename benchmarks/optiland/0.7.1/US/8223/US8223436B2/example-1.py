"""Tele extender behind the lens, 9 elements, 2 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = -49.0  # of the object

ROWS = [  # radius, thickness, index
    (85.911, 1.2, 1.83481),  # 1
    (19.084, 7.8, 1.59551),
    (-62.129, 4.42, None),
    (-94.475, 1.2, 1.7725),
    (16.798, 11.2, 1.65412),  # 5
    (-21.079, 1.2, 1.7725),
    (56.504, 2.18, None),
    (48.089, 4.36, 1.69895),
    (-123.608, 1.7, None),
    (-39.122, 1.2, 1.92286),  # 10
    (-1369.218, 2.29, None),
    (-187.967, 6.57, 1.65412),
    (-24.27, 0.15, None),
    (-85.052, 1.5, 1.7725),
    (-1401.904, 57.31, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8223436B2/example-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
