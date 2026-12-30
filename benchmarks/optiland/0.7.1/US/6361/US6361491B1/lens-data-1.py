"""Endoscope objective, 9 elements, -1.493 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.075  # no value depends on it
DISTANCE = 11.7  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.5, 1.516),  # 1
    (INF, 0.03, None),
    (INF, 1.12, 1.835),
    (-2.297, 0.54, None),
    (2.297, 1.12, 1.835),  # 5
    (INF, 0.74, None),
    (INF, 0.03, None),
    (INF, 3.61, None),
    (7.721, 0.8, 1.883),
    (INF, 1.84, None),  # 10
    (2.024, 1.03, 1.773),
    (-12.96, 0.3, 1.593),
    (1.009, 1.2, None),
    (1.686, 0.88, 1.773),
    (-4.362, 0.32, 1.648),  # 15
    (1.762, 0.11, None),
    (INF, 0.03, None),
    (INF, 0.5, 1.516),
    (INF, 0.09, None),
    (INF, 1.2, 1.883),  # 20
    (INF, 0.1, None),
    (3.625, 1.1, 1.847),
    (1.322, 1.92, 1.729),
    (-5.682, 0.83, None),
    (INF, 1.6, 1.514),  # 25
    (INF, 0.79, 1.516),
    (INF, 0.5, 1.497),
    (INF, 0.1439353, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6361491B1/lens-data-1")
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
out["img"] = focus(lens)
print(json.dumps(out))
