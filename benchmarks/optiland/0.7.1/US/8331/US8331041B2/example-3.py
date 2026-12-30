"""Endoscope objective that looks backwards, 7 elements, 0.57 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.028  # no value depends on it

ROWS = [  # radius, thickness, index
    (4.079, 0.5, 1.883),  # 1
    (1.425, 0.66, None),
    (6.765, 0.36, 1.816),
    (0.729, 1.19, None),
    (INF, 0.03, None),  # 5
    (INF, 0.37, None),
    (INF, 1.32, 1.883),
    (-2.28, 0.04, None),
    (INF, 0.62, 1.7725),
    (-2.211, 0.32, 1.84666),  # 10
    (-3.127, 0.04, None),
    (INF, 0.3, 1.518),
    (INF, 0.04, None),
    (3.968, 1.33, 1.7725),
    (-1.273, 0.28, 1.92286),  # 15
    (10.721, 0.57, None),
    (INF, 0.03, None),
    (INF, 0.75, 1.51633),
    (INF, 0.01, 1.51),
    (INF, 0.4, 1.61061),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8331041B2/example-3")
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
