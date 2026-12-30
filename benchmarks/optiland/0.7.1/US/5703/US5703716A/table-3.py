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
EPD = 0.59  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 5.4, 1.90864),  # 1
    (-62.96342, 0.1, None),
    (39.29801, 6.23, 1.90864),
    (145.68096, 37.949, None),
    (160.09785, 0.9, 1.50349),  # 5
    (11.78913, 3.6, None),
    (-25.46913, 0.9, 1.50349),
    (19.55444, 3.3, 1.90864),
    (-89.97775, 0.6, None),
    (INF, 76.62, 1.57125),  # 10
    (INF, 0.9, None),
    (INF, 22.1, None),
    (43.6562, 1.5, 1.67765),
    (40.75729, 3.5, None),
    (58.45638, 1.2, 1.81267),  # 15
    (29.62691, 4.2, 1.49926),
    (-47.20423, 2.7, None),
    (34.13319, 3.0, 1.75151),
    (663.15356, 4.9, None),
    (INF, 11.0, 1.51872),  # 20
    (INF, 29.0, 1.60718),
    (INF, 8.912294, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5703716A/table-3")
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
