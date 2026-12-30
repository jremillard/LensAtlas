"""Relay lens 1:1 for changing the lens of a camera, NA 0.125, image circle 43 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it
DISTANCE = 3.0  # of the object

ROWS = [  # radius, thickness, index
    (800.0, 9.0, 1.816),  # 1
    (-200.0436, 1.0, None),
    (224.3002, 11.0, 1.816),
    (-73.9653, 66.7, None),
    (-58.3104, 4.0, 1.6134),  # 5
    (55.3768, 4.0, None),
    (367.6259, 12.1, 1.72916),
    (-70.6954, 0.2, None),
    (75.9884, 7.7, 1.603),
    (-241.3472, 1.2, None),  # 10
    (43.3465, 14.39, 1.49782),
    (-45.0, 4.7, 1.74077),
    (-35.0, 3.0, 1.6134),
    (29.0, 9.47, None),
    (INF, 7.0, None),  # 15
    (-47.3614, 6.6, 1.6134),
    (57.3481, 5.5, 1.8081),
    (115.2202, 9.2, 1.603),
    (-48.2142, 0.2, None),
    (-608.5863, 3.0, 1.6134),  # 20
    (35.0378, 16.0, 1.59319),
    (-79.891, 1.4, None),
    (48.7887, 23.0, 1.603),
    (-74.7527, 4.0, 1.673),
    (-124.784, 21.92, None),  # 25
    (-34.4119, 5.0, 1.56384),
    (42.1197, 44.05, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10281693B2/example-1")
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
