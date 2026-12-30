"""Camera lens, 10 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.753, 0.288, 1.70154),  # 1
    (8.015, 0.008, None),
    (1.52, 0.175, 1.76182),
    (0.96, 0.238, None),
    (2.365, 0.121, 1.72342),  # 5
    (0.782, 0.24, None),
    (6.459, 0.102, 1.72342),
    (1.14, 0.321, None),
    (-221.088, 0.228, 1.84666),
    (-2.672, 0.394, None),  # 10
    (5.771, 0.863, 1.48749),
    (-1.236, 1.568, None),
    (-1.664, 0.369, 1.48749),
    (-0.688, 0.121, 1.84666),
    (-1.408, 0.081, None),  # 15
    (-61.789, 0.29, 1.62299),
    (-1.683, 0.008, None),
    (2.911, 0.208, 1.62299),
    (78.015, 0.693, None),
    (INF, 1.345, 1.5168),  # 20
    (INF, -0.0001398057, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5949589A/table-3")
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
out["f_1R"] = focal_length(build(ROWS[8:10]))
print(json.dumps(out))
