"""Endoscope objective with a variable direction of view, 5 elements, 1 mm, f/4.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.852, 0.126, 1.806098),  # 1
    (0.616, 0.149, None),
    (INF, 0.316, 2.0033),
    (INF, 0.316, 2.0033),
    (INF, 0.063, None),  # 5
    (INF, 0.41, 2.0033),
    (INF, 0.316, 2.0033),
    (INF, 0.076, None),
    (INF, 0.019, None),
    (INF, 0.379, 2.0033),  # 10
    (INF, 0.379, 2.0033),
    (INF, 0.082, None),
    (-2.751, 0.253, 1.806098),
    (-1.547, 0.019, None),
    (2.321, 0.316, 1.882997),  # 15
    (-5.742, 0.237, None),
    (2.179, 0.158, 1.84666),
    (0.804, 0.442, 1.496999),
    (INF, 1.313, None),
    (INF, 0.253, 1.51633),  # 20
    (INF, 0.221, 1.6135),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10054783B2/example-2")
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
