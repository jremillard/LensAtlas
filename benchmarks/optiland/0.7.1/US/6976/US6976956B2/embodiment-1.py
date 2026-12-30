"""Stereo endoscope with relay lenses, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.093  # no value depends on it
DISTANCE = 42.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.4, 1.7682),  # 1
    (INF, 0.3, None),
    (2.4658, 0.563, 1.883),
    (0.7855, 0.453, None),
    (INF, 0.4, 1.8061),  # 5
    (INF, 3.34, 1.8061),
    (-2.7844, 0.3, None),
    (-4.5712, 0.4, 1.62004),
    (13.185, 0.73, 1.788),
    (-3.7741, 0.3, None),  # 10
    (6.2003, 1.949, 1.60311),
    (-1.6595, 0.409, 1.84666),
    (-2.4812, 0.306, None),
    (-2.3688, 0.4, 1.78472),
    (-82.9824, 0.4, 1.6968),  # 15
    (-7.6931, 7.5, None),
    (17.7721, 38.862, 1.51633),
    (-8.3001, 6.881, 1.85026),
    (-24.9616, 0.914, None),
    (36.2005, 1.0, 1.8061),  # 20
    (INF, 10.265, 1.51633),
    (INF, 1.0, 1.8061),
    (-36.2005, 0.914, None),
    (24.9616, 6.881, 1.85026),
    (8.3001, 38.862, 1.51633),  # 25
    (-17.7721, 10.0, None),
    (17.7721, 38.862, 1.51633),
    (-8.3001, 6.881, 1.85026),
    (-24.9616, 0.914, None),
    (36.2005, 1.0, 1.8061),  # 30
    (INF, 10.265, 1.51633),
    (INF, 1.0, 1.8061),
    (-36.2005, 0.914, None),
    (24.9616, 6.881, 1.85026),
    (8.3001, 38.862, 1.51633),  # 35
    (-17.7721, 10.0, None),
    (17.7721, 38.862, 1.51633),
    (-8.3001, 6.881, 1.85026),
    (-24.9616, 0.914, None),
    (36.2005, 1.0, 1.8061),  # 40
    (INF, 10.265, 1.51633),
    (INF, 1.0, 1.8061),
    (-36.2005, 0.914, None),
    (24.9616, 6.881, 1.85026),
    (8.3001, 38.862, 1.51633),  # 45
    (-17.7721, 5.0, None),  # 46
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6976956B2/embodiment-1")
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


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
