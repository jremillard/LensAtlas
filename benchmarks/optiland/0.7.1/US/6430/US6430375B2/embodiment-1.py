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
    (95.0, 7.4, 1.56883),  # 1
    (INF, 0.0, None),
    (INF, 115.862, 1.56883),
    (INF, 1.5, None),
    (13.727, 2.737, 1.72916),  # 5
    (-36.947, 2.48, None),
    (-10.8, 1.5, 1.8),
    (24.042, 2.362, None),
    (-12.075, 3.664, 1.72916),
    (-11.438, 0.2, None),  # 10
    (-499.826, 2.988, 1.7725),
    (-22.994, 0.2, None),
    (30.525, 4.525, 1.7725),
    (-25.971, 5.141, None),
    (-12.499, 2.74, 1.69162),  # 15
    (40.483, 4.526, None),
    (-71.739, 5.403, 1.7725),
    (-15.088, 11.705, None),
    (-108.597, 3.193, 1.8),
    (-32.221, 0.368, None),  # 20
    (45.671, 1.0, 1.80518),
    (15.863, 2.181, None),
    (53.767, 3.748, 1.79999),
    (-47.346, 13.097, None),
    (-46.843, 4.742, 1.79999),  # 25
    (-13.473, 1.0, 1.73435),
    (-20.933, 0.0, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6430375B2/embodiment-1")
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
