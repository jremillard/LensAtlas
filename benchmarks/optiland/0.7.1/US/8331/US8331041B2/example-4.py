"""Endoscope objective that looks backwards, 7 elements, 0.57 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.029  # no value depends on it

ROWS = [  # radius, thickness, index
    (3.626, 0.5, 2.17),  # 1
    (1.25, 0.6, None),
    (6.99, 0.35, 1.7725),
    (0.65, 0.95, None),
    (INF, 0.2, None),  # 5
    (INF, 1.07, 1.48749),
    (-2.24, 0.03, None),
    (INF, 0.7, 1.48749),
    (-2.051, 0.03, None),
    (INF, 0.64, 1.48749),  # 10
    (-3.403, 0.03, None),
    (INF, 0.3, 1.518),
    (INF, 0.04, None),
    (2.898, 1.6, 1.72916),
    (-1.3, 0.35, 1.92286),  # 15
    (8.0, 0.57, None),
    (INF, 0.03, None),
    (INF, 0.75, 1.51633),
    (INF, 0.01, 1.51),
    (INF, 0.4, 1.61061),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8331041B2/example-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
