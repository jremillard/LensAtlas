"""Relay lens 1:1 for changing the lens of a camera, NA 0.125, image circle 43 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it
DISTANCE = 3.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 10.0, 1.816),  # 1
    (-47.002, 22.5, None),
    (INF, 45.7, None),
    (INF, 22.5, None),
    (65.464, 4.05, 1.6134),  # 5
    (39.623, 4.0, None),
    (66.819, 10.05, 1.72916),
    (-160.956, 0.2, None),
    (31.604, 8.0, 1.49782),
    (-48.713, 6.0, 1.6134),  # 10
    (25.641, 3.5, None),
    (INF, 3.5, None),
    (-38.229, 11.2, 1.6134),
    (38.229, 5.5, 1.8081),
    (76.42, 8.9, 1.59319),  # 15
    (-45.153, 0.2, None),
    (-70.031, 3.9, 1.6134),
    (34.993, 19.95, 1.59319),
    (-62.19, 1.4, None),
    (58.411, 19.0, 1.603),  # 20
    (-68.336, 6.0, 1.6134),
    (-193.973, 0.5, None),
    (54.218, 10.05, 1.72916),
    (102.758, 17.45, None),
    (-53.529, 3.9, 1.56384),  # 25
    (26.828, 45.4, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10281693B2/example-4")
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
out["image"] = focus(lens)
out["exp"] = None  # this program cannot calculate it
print(json.dumps(out))
