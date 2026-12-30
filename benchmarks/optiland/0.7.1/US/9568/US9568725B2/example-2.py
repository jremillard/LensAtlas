"""Endoscope objective, 6 elements, 1.092 mm, f/3.019. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.055  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.4887, 1.88815),  # 1
    (1.2969, 1.0452, None),
    (3.2461, 0.7126, 1.93429),
    (3.9951, 0.3873, None),
    (INF, 0.8909, 1.515),  # 5
    (INF, 0.0668, None),
    (INF, 0.2221, None),
    (6.3541, 1.4474, 1.83945),
    (-3.5783, 0.2223, None),
    (3.2639, 1.7463, 1.69979),  # 10
    (-1.8928, 0.5568, 1.93429),
    (INF, 0.5738, None),
    (3.1989, 1.0022, 1.51825),
    (INF, 0.0223, 1.515),
    (INF, 0.7795, 1.507),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9568725B2/example-2")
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
