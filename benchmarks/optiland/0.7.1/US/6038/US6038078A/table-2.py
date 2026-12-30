"""Projection lens, 10 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.5541, 0.0304, 1.5814),  # 1
    (0.3727, 0.1007, 1.497),
    (4.5188, 0.0017, None),
    (0.3608, 0.0762, 1.7158),
    (1.1565, 0.05, None),  # 5
    (1.2073, 0.0221, 1.49),
    (0.2227, 0.0939, None),
    (0.3839, 0.0312, 1.6396),
    (0.7376, 0.0512, None),
    (-6.8188, 0.0194, 1.6337),  # 10
    (0.3373, 0.1684, None),
    (-0.2671, 0.0249, 1.6727),
    (0.5048, 0.1052, 1.6204),
    (-0.4646, 0.0017, None),
    (1.3871, 0.0893, 1.7132),  # 15
    (-0.5841, 0.1302, None),
    (0.6003, 0.0487, 1.7523),
    (1.3692, 0.083, None),
    (INF, 0.3322, 1.5163),
    (INF, 3.87089e-05, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6038078A/table-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
out["F2"] = focal_length(build(ROWS[5:11]))
out["F3"] = focal_length(build(ROWS[11:18]))
out["F2S"] = focal_length(build(ROWS[7:9]))
print(json.dumps(out))
