"""Endoscope relay of glass rods, 100 mm from image to image. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 3.415  # of the object

ROWS = [  # radius, thickness, index
    (17.544, 33.36, 1.51633),  # 1
    (-9.122, 3.03, None),
    (-5.48, 5.69, 1.56732),
    (INF, 3.37, 1.51633),
    (-9.121, 2.27, None),  # 5
    (9.121, 3.37, 1.51633),
    (INF, 5.69, 1.56732),
    (5.48, 3.03, None),
    (9.122, 33.36, 1.51633),
    (-17.544, 3.415, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4693568A/embodiment-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["f_half"] = focal_length(build(ROWS[1:5], front=1.51633))
print(json.dumps(out))
