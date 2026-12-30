"""Endoscope objective, 6 elements, 1.047 mm, f/2.979. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.052  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.4454, 1.88815),  # 1
    (1.3675, 1.069, None),
    (-10.2962, 1.0022, 1.93429),
    (-5.6258, 0.3341, None),
    (INF, 0.8909, 1.49557),  # 5
    (INF, 0.0668, None),
    (INF, 0.4009, None),
    (9.4766, 1.559, 1.88815),
    (-3.5835, 0.2227, None),
    (3.9243, 1.559, 1.69979),  # 10
    (-1.9065, 0.6682, 1.93429),
    (INF, 0.5791, None),
    (3.5835, 1.0022, 1.51825),
    (INF, 0.0223, 1.515),
    (INF, 0.7795, 1.507),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9568725B2/example-1")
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
