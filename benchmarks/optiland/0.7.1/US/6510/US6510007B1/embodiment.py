"""Collecting lens for a flow cytometer, NA 1.2, about 11 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.72  # no value depends on it
DISTANCE = 0.0889  # of the object
OBJECT_INDEX = 1.333

ROWS = [  # radius, thickness, index
    (INF, 1.94, 1.45857),  # 1
    (INF, 0.1682, 1.4655),
    (INF, 0.8, 1.5168),
    (INF, 3.915, 1.5168),
    (-4.66, 1.5, None),  # 5
    (-16.918, 5.0, 1.5168),
    (-10.894, 1.0, None),
    (-26.836, 5.0, 1.5168),
    (-15.008, 1.0, None),
    (-103.704, 9.0, 1.5168),  # 10
    (-14.012, 3.0, 1.68893),
    (-34.38, 2.0, None),
    (123.446, 3.0, 1.68893),
    (34.38, 12.0, 1.5168),
    (-36.554, 126.731, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6510007B1/embodiment")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
out["bf"] = focus(lens)
print(json.dumps(out))
