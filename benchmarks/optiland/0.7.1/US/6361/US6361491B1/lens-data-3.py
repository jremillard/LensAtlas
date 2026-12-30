"""Endoscope objective, 9 elements, -4.0873 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 0.2  # no value depends on it
DISTANCE = 29.9  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.5, 1.883),  # 1
    (INF, 0.2, None),
    (INF, 2.6, 1.883),
    (INF, 0.1, None),
    (INF, 4.56, 1.883),  # 5
    (INF, 1.25, 1.729),
    (-5.202, 2.8, None),
    (5.202, 1.25, 1.729),
    (INF, 2.9, 1.883),
    (INF, 1.0, None),  # 10
    (INF, 0.03, None),
    (INF, 3.61, None),
    (7.721, 0.8, 1.883),
    (INF, 1.84, None),
    (2.024, 1.03, 1.773),  # 15
    (-12.96, 0.3, 1.593),
    (1.009, 1.2, None),
    (1.686, 0.88, 1.773),
    (-4.362, 0.32, 1.648),
    (1.762, 0.11, None),  # 20
    (INF, 0.03, None),
    (INF, 0.4, 1.516),
    (INF, 0.09, None),
    (INF, 1.2, 1.883),
    (INF, 0.1, None),  # 25
    (3.567, 1.0, 1.847),
    (1.273, 2.02, 1.729),
    (-5.682, 0.83, None),
    (INF, 1.6, 1.514),
    (INF, 0.79, 1.516),  # 30
    (INF, 0.5, 1.497),
    (INF, 0.1150376, None),  # 32
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6361491B1/lens-data-3")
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
