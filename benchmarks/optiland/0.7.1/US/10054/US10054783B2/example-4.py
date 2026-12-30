"""Endoscope objective with a variable direction of view, 5 elements, 1 mm, f/3.73. Optiland 0.7.1.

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
    (5.617835, 0.1791428, 1.806098),  # 1
    (0.819238, 0.2025591, None),
    (INF, 0.4477511, 2.0033),
    (INF, 0.4477511, 2.0033),
    (INF, 0.08955022, None),  # 5
    (INF, 0.5820765, 2.0033),
    (INF, 0.4477511, 2.0033),
    (INF, 0.1074603, None),
    (INF, 0.02686507, None),
    (INF, 0.5373013, 2.0033),  # 10
    (INF, 0.5373013, 2.0033),
    (INF, 0.1164153, None),
    (-13.4875, 0.3582857, 1.806098),
    (-2.391508, 0.02686507, None),
    (2.447604, 0.4477511, 1.882997),  # 15
    (18.23645, 0.2325315, None),
    (2.986169, 0.2238756, 1.84666),
    (1.052876, 0.6268516, 1.496999),
    (-5.667179, 1.478543, None),
    (INF, 0.3582857, 1.51633),  # 20
    (INF, 0.3134258, 1.6135),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10054783B2/example-4")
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
