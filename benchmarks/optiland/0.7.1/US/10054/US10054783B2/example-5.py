"""Endoscope objective with a variable direction of view, 5 elements, 1.99 mm, f/4.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.1  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.825, 1.882997),  # 1
    (INF, 0.825, 1.882997),
    (INF, 0.1, None),
    (INF, 0.55, 1.882997),
    (INF, 0.55, 1.882997),  # 5
    (INF, 0.1, None),
    (INF, 0.0, None),
    (INF, 0.55, 1.882997),
    (INF, 0.55, 1.882997),
    (INF, 0.23, None),  # 10
    (-1.295, 0.25, 1.518229),
    (INF, 0.55, 1.882997),
    (-1.953, 0.03, None),
    (7.916, 0.5, 1.882997),
    (-6.283, 0.03, None),  # 15
    (2.316, 0.7, 1.693495),
    (-5.137, 0.25, 1.95906),
    (3.222, 0.658, None),
    (INF, 0.5, 1.51633),
    (INF, 0.7, 1.617722),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10054783B2/example-5")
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


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
