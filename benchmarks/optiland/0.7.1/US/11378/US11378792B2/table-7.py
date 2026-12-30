"""Oil immersion microscope objective for a smartphone microscope, 100x, NA 1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.095  # no value depends on it
DISTANCE = 0.17  # of the object
OBJECT_INDEX = 1.52308

ROWS = [  # radius, thickness, index
    (INF, 0.23, 1.515),  # 1
    (INF, 0.88, 1.51633),
    (-0.867, 0.08, None),
    (-7.059, 1.53, 1.6425),
    (-2.385, 0.22, None),  # 5
    (14.444, 1.41, 1.7495),
    (4.55, 2.15, 1.497),
    (-4.516, 2.03, None),
    (16.797, 1.04, 1.72825),
    (4.005, 1.72, 1.50137),  # 10
    (-27.689, 33.6, None),
    (INF, 150.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US11378792B2/table-7")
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
