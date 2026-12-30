"""Microscope objective with a liquid lens for focusing, 45x/0.50. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.18  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 18.98786, None),  # 1
    (8.6135, 2.8, 1.54739),
    (-4.8225, 2.2, 1.55232),
    (3.125, 0.75, None),
    (INF, 0.1, None),  # 5
    (INF, 0.9, 1.52309),
    (INF, 0.96, 1.38417),
    (INF, 0.33, 1.38417),
    (INF, 0.71, 1.50635),
    (INF, 0.2, 1.50635),  # 10
    (INF, 0.55, 1.52309),
    (INF, 0.75, None),
    (-10.995, 1.2, 1.63775),
    (10.447, 1.8, 1.52855),
    (-7.641, 0.16, None),  # 15
    (5.6636, 2.5, 1.63775),
    (3.2393, 3.5, 1.43875),
    (-33.764, 0.445, None),
    (3.9251, 2.28, 1.52855),
    (-17.675, 0.16, None),  # 20
    (3.045, 2.1, 1.52855),
    (-2.7205, 0.9, 1.883),
    (3.1645, 0.54705, None),
    (INF, 0.17, 1.51112),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11693223B2/table-2")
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
