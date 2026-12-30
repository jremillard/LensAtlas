"""Relay lens to use small-camera sensors with film lenses, 9 elements, 0.1848 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.61  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 5.4, 1.90864),  # 1
    (-62.963, 0.1, None),
    (39.298, 6.2, 1.90864),
    (145.681, 37.579, None),
    (92.089, 0.9, 1.50349),  # 5
    (11.637, 3.6, None),
    (-26.027, 0.9, 1.5204),
    (19.554, 3.3, 1.90864),
    (-94.606, 0.6, None),
    (INF, 76.62, 1.57125),  # 10
    (INF, 0.9, None),
    (INF, 13.151, None),
    (67.878, 1.5, 1.67765),
    (36.476, 3.5, None),
    (48.958, 1.2, 1.81267),  # 15
    (29.138, 4.2, 1.49926),
    (-46.387, 2.7, None),
    (36.103, 3.0, 1.75151),
    (-131.562, 1.971, None),
    (INF, 11.0, 1.51872),  # 20
    (INF, 29.0, 1.60718),
    (INF, 11.242585, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5703716A/table-1")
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
out["f_3"] = focal_length(build(ROWS[12:19]))
out["f_r"] = focal_length(build(ROWS[4:19]))
print(json.dumps(out))
