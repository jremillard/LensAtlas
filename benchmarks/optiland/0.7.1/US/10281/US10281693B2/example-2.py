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
    (INF, 9.0, 1.816),  # 1
    (-51.5089, 1.0, None),
    (105.0, 5.0, 1.816),
    (173.0571, 80.44, None),
    (70.8043, 3.0, 1.6134),  # 5
    (37.3171, 5.0, None),
    (79.3434, 10.0, 1.72916),
    (-217.8876, 0.2, None),
    (37.6569, 10.55, 1.49782),
    (-35.6797, 7.7, 1.6134),  # 10
    (31.6997, 3.4, None),
    (INF, 5.5, None),
    (-31.7526, 6.6, 1.6134),
    (54.7717, 5.5, 1.8081),
    (151.5919, 10.36, 1.603),  # 15
    (-42.6892, 0.2, None),
    (-255.386, 4.0, 1.6134),
    (46.7755, 17.0, 1.59319),
    (-76.3925, 1.4, None),
    (60.0, 19.0, 1.59319),  # 20
    (-47.098, 6.0, 1.6134),
    (-205.7179, 0.5, None),
    (94.098, 10.0, 1.72916),
    (439.4193, 23.15, None),
    (-40.1367, 5.0, 1.56384),  # 25
    (33.1433, 44.0, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10281693B2/example-2")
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
