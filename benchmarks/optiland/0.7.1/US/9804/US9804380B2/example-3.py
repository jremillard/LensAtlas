"""Endoscope objective for use in water, 6 elements, 0.525 mm, f/4.761. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.026  # no value depends on it
OBJECT_INDEX = 1.333

ROWS = [  # radius, thickness, index
    (INF, 0.25, 1.7682),  # 1
    (0.639, 0.41, None),
    (-1.354, 0.3, 2.0033),
    (INF, 0.25, None),
    (INF, 0.06, None),  # 5
    (INF, 0.72, 1.58144),
    (-0.874, 0.08, None),
    (INF, 0.3, 1.521),
    (INF, 0.03, None),
    (INF, 0.49, 1.7725),  # 10
    (-1.869, 0.05, None),
    (2.256, 0.71, 1.58913),
    (-1.345, 0.3, 1.95906),
    (-22.3, 0.42, None),
    (INF, 1.05, 1.51633),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US9804380B2/example-3")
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


out = {}
lens = build(ROWS, front=OBJECT_INDEX)
out["f"] = focal_length(lens)
print(json.dumps(out))
