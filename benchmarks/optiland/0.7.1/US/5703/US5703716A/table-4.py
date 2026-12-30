"""Relay lens to use small-camera sensors with film lenses, 8 elements, 0.184 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.58  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 5.2, 1.90864),  # 1
    (-60.66063, 0.1, None),
    (39.77479, 5.6, 1.90864),
    (132.04737, 38.642, None),
    (152.54243, 1.0, 1.5343),  # 5
    (13.77192, 3.5, None),
    (-36.28392, 1.0, 1.5204),
    (22.53874, 3.0, 1.90864),
    (-129.54592, 0.7, None),
    (INF, 76.62, 1.57125),  # 10
    (INF, 2.9, None),
    (INF, 27.205, None),
    (72.00194, 1.2, 1.81267),
    (31.11633, 3.8, 1.49926),
    (-40.35496, 2.7, None),  # 15
    (32.46652, 2.2, 1.80822),
    (154.56008, 4.897, None),
    (INF, 11.0, 1.51872),
    (INF, 29.0, 1.60718),
    (INF, 9.245919, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5703716A/table-4")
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
out["f_3"] = focal_length(build(ROWS[12:17]))
out["f_r"] = focal_length(build(ROWS[4:17]))
print(json.dumps(out))
