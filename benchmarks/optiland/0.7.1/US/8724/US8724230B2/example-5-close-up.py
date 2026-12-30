"""Endoscope objective, 5 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.055  # no value depends on it
DISTANCE = 3.305  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.33, 1.883),  # 1
    (0.644, 0.376, None),
    (3.038, 1.474, 1.67),
    (-1.172, 0.025, None),
    (INF, 0.025, None),  # 5
    (INF, 0.124, None),
    (0.885, 0.248, 1.883),
    (0.766, 0.628, None),
    (3.332, 1.105, 1.729),
    (-1.194, 0.33, 1.923),  # 10
    (-3.244, 0.083, None),
    (INF, 0.256, 1.494),
    (INF, 0.556, None),
    (INF, 0.62, 1.516),
    (INF, 0.008, 1.51),  # 15
    (INF, 0.537, 1.504),
    (INF, 0.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8724230B2/example-5-close-up")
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
out["bf"] = focus(lens)
print(json.dumps(out))
