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
    (800.0, 5.0, 1.738),  # 1
    (158.0586, 1.0, None),
    (116.9771, 15.0, 1.816),
    (-53.0103, 58.51, None),
    (-39.3958, 4.0, 1.6134),  # 5
    (88.2832, 4.0, None),
    (-394.357, 12.1, 1.72916),
    (-69.6984, 0.2, None),
    (88.828, 7.7, 1.603),
    (-164.197, 0.2, None),  # 10
    (43.2243, 16.64, 1.49782),
    (-30.2572, 4.7, 1.6727),
    (-23.2532, 3.5, 1.6134),
    (34.2771, 7.79, None),
    (INF, 12.2, None),  # 15
    (-73.0899, 4.5, 1.6134),
    (53.8337, 8.36, 1.8081),
    (89.6646, 13.94, 1.59319),
    (-52.2802, 1.4, None),
    (75.0836, 20.0, 1.59319),  # 20
    (-55.0, 4.0, 1.6134),
    (-186.878, 1.4, None),
    (52.0327, 18.0, 1.59319),
    (-50.0, 4.0, 1.6134),
    (996.0024, 15.5, None),  # 25
    (-64.8647, 5.0, 1.56384),
    (27.6331, 44.8, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10281693B2/example-3")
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
