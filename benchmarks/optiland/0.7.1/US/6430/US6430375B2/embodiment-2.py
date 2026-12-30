"""Viewfinder with relay lens for a reflex camera, magnification 0.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (105.0, 7.4, 1.56883),  # 1
    (INF, 0.0, None),
    (INF, 115.862, 1.56883),
    (INF, 1.5, None),
    (14.971, 3.207, 1.72916),  # 5
    (-36.905, 2.294, None),
    (-10.478, 1.5, 1.80518),
    (33.118, 2.412, None),
    (-11.639, 1.615, 1.7725),
    (-10.768, 0.2, None),  # 10
    (-35.956, 3.041, 1.7725),
    (-15.493, 0.2, None),
    (25.845, 5.562, 1.7725),
    (-25.845, 6.347, None),
    (-11.365, 1.5, 1.79952),  # 15
    (131.954, 3.426, None),
    (-27.97, 5.772, 1.7725),
    (-13.576, 9.0, None),
    (48.202, 4.369, 1.834),
    (-48.202, 7.8, None),  # 20
    (29.978, 1.0, 1.84666),
    (11.701, 2.905, None),
    (39.076, 3.347, 1.7725),
    (-39.076, 6.275, None),
    (-21.839, 6.727, 1.7725),  # 25
    (-10.4, 1.0, 1.62004),
    (-17.988, 0.0, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6430375B2/embodiment-2")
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
out["f_relay"] = focal_length(build(ROWS[4:18]))
out["f_magnifier"] = focal_length(build(ROWS[18:27]))
out["f_relay_negative"] = focal_length(build(ROWS[14:16]))
out["f_magnifier_negative"] = focal_length(build(ROWS[20:22]))
print(json.dumps(out))
