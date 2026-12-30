"""Relay lens of a rigid endoscope, 8 lenses, NA 0.1246. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 1.3469  # of the object

ROWS = [  # radius, thickness, index
    (5.5824, 3.8133, 2.01169),  # 1
    (-4.3058, 0.6304, 1.62409),
    (2.0846, 0.4326, None),
    (3.3001, 4.594, 1.43985),
    (-1.6484, 0.3877, 1.51825),  # 5
    (-2.8785, 0.0852, None),
    (INF, 0.0852, None),
    (2.8785, 0.3877, 1.51825),
    (1.6484, 4.594, 1.43985),
    (-3.3001, 0.4326, None),  # 10
    (-2.0846, 0.6304, 1.62409),
    (4.3058, 3.8133, 2.01169),
    (-5.5824, 1.3469, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10859811B2/example-4")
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
out["TL"] = None  # this program cannot calculate it
print(json.dumps(out))
