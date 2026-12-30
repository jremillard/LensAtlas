"""Endoscope objective, 8 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.609, 1.883),  # 1
    (1.7677, 1.1244, None),
    (INF, 0.0459, None),
    (INF, 1.1218, None),
    (-6.7859, 0.4546, 1.883),  # 5
    (3.4679, 0.3788, None),
    (-34.9131, 0.7425, 1.92286),
    (-3.0411, 0.6829, None),
    (-108.8804, 0.7184, 1.51633),
    (INF, 0.9804, None),  # 10
    (INF, 0.1515, None),
    (-10.7619, 0.894, 1.53172),
    (-1.697, 0.3788, 2.0033),
    (-2.2508, 0.0758, None),
    (5.4666, 0.9092, 1.48749),  # 15
    (-2.1303, 0.4546, 1.92286),
    (-3.6797, 0.2995, None),
    (INF, 0.9983, 1.51633),
    (INF, 1.2678, None),
    (INF, 0.0399, None),  # 20
    (INF, 2.3161, 1.51633),
    (INF, 1.4975, 1.61062),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9182585B2/lens-table-8")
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
