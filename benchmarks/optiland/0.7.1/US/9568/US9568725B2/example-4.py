"""Endoscope objective, 6 elements, 1.091 mm, f/3.054. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.055  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.4485, 1.88815),  # 1
    (1.2941, 1.011, None),
    (INF, 0.8909, 1.515),
    (INF, 0.2636, None),
    (1.9246, 0.6927, 1.93429),  # 5
    (1.7733, 0.3211, None),
    (INF, 0.0668, None),
    (INF, 0.293, None),
    (4.9425, 1.1191, 1.82017),
    (-3.2375, 0.2221, None),  # 10
    (2.8952, 1.5588, 1.64129),
    (-1.7817, 0.5566, 1.93429),
    (171.5852, 0.5563, None),
    (3.117, 1.0022, 1.51825),
    (INF, 0.0223, 1.515),  # 15
    (INF, 0.7795, 1.507),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9568725B2/example-4")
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
