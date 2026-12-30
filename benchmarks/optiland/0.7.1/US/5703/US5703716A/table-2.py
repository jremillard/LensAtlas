"""Relay lens to use small-camera sensors with film lenses, 9 elements, 0.184 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 5.2, 1.90864),  # 1
    (-161.61368, 0.1, None),
    (39.72515, 5.6, 1.90864),
    (132.04733, 38.703, None),
    (184.45498, 1.0, 1.51679),  # 5
    (13.34484, 3.5, None),
    (-33.71448, 1.0, 1.5204),
    (22.53874, 3.0, 1.90864),
    (-111.28264, 0.7, None),
    (INF, 76.62, 1.57125),  # 10
    (INF, 2.92, None),
    (INF, 19.908, None),
    (63.21907, 1.2, 1.81267),
    (27.11073, 1.0, None),
    (28.52426, 3.8, 1.49926),  # 15
    (-43.70318, 2.7, None),
    (37.18757, 2.2, 1.79192),
    (-815.63911, 2.9, None),
    (INF, 11.0, 1.51872),
    (INF, 29.0, 1.60718),  # 20
    (INF, 10.597026, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5703716A/table-2")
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
out["f_2"] = focal_length(build(ROWS[4:9]))
out["f_3"] = focal_length(build(ROWS[12:18]))
out["f_r"] = focal_length(build(ROWS[4:18]))
print(json.dumps(out))
