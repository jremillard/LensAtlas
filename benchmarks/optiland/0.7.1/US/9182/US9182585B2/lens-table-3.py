"""Endoscope objective, 6 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.5353, 1.883),  # 1
    (1.1348, 0.5233, None),
    (INF, 0.1337, None),
    (-5.5758, 1.2513, 2.0033),
    (-2.5855, 0.5342, None),  # 5
    (-34.9936, 0.3156, 1.48749),
    (INF, 0.0669, None),
    (INF, 0.9056, None),
    (-7.109, 0.6044, 1.883),
    (-2.2737, 0.0439, None),  # 10
    (3.6328, 0.9594, 1.6968),
    (-1.7382, 0.4014, 1.92286),
    (-7.3173, 0.1338, None),
    (INF, 0.4148, 1.51633),
    (INF, 0.5432, None),  # 15
    (INF, 0.8029, 1.51633),
    (INF, 0.0134, 1.513),
    (INF, 0.8029, 1.506),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9182585B2/lens-table-3")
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
