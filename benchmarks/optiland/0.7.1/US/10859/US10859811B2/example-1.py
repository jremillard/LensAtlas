"""Relay lens of a rigid endoscope, 8 lenses, NA 0.1. Optiland 0.7.1.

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
DISTANCE = 1.692  # of the object

ROWS = [  # radius, thickness, index
    (4.3492, 3.4484, 1.88815),  # 1
    (-2.3878, 0.9814, 1.67718),
    (1.5712, 0.6227, None),
    (2.8873, 3.5804, 1.49846),
    (-1.6244, 0.6768, 1.51825),  # 5
    (-3.3614, 0.1692, None),
    (INF, 0.1692, None),
    (3.3614, 0.6768, 1.51825),
    (1.6244, 3.5804, 1.49846),
    (-2.8873, 0.6227, None),  # 10
    (-1.5712, 0.9814, 1.67718),
    (2.3878, 3.4484, 1.88815),
    (-4.3492, 1.692, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10859811B2/example-1")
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
