"""Endoscope objective with a variable direction of view, 5 elements, 1.584 mm, f/4.479. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.079  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.932838, 0.2000473, 1.806098),  # 1
    (0.9752386, 0.2364146, None),
    (INF, 0.5, 2.0033),
    (INF, 0.5, 2.0033),
    (INF, 0.1, None),  # 5
    (INF, 0.65, 2.0033),
    (INF, 0.5, 2.0033),
    (INF, 0.12, None),
    (INF, 0.03, None),
    (INF, 0.600142, 2.0033),  # 10
    (INF, 0.600142, 2.0033),
    (INF, 0.13, None),
    (-4.357899, 0.4000947, 1.806098),
    (-2.450486, 0.03, None),
    (3.676665, 0.5, 1.882997),  # 15
    (-9.095195, 0.3749307, None),
    (3.451026, 0.25, 1.84666),
    (1.273489, 0.7, 1.496999),
    (INF, 0.03, None),
    (INF, 0.3, 1.51633),  # 20
    (INF, 1.840969, None),
    (INF, 0.4000947, 1.51633),
    (INF, 0.35, 1.6135),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10054783B2/example-7")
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
