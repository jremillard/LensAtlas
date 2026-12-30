"""Projection lens, 9 elements, 59.184 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 860.262  # of the object

ROWS = [  # radius, thickness, index
    (100.895, 3.0, 1.59143),  # 1
    (53.046, 10.0, None),
    (210.76, 10.0, 1.62408),
    (-206.408, 0.2, None),
    (103.776, 3.0, 1.66152),  # 5
    (40.64, 36.72, None),
    (-220.334, 2.0, 1.6966),
    (30.282, 9.3, 1.62408),
    (-536.612, 69.98, None),
    (-267.106, 2.0, 1.79192),  # 10
    (127.437, 7.6, 1.51825),
    (-118.744, 3.07, None),
    (-417.756, 6.7, 1.51825),
    (-86.225, 0.2, None),
    (215.46, 7.5, 1.51825),  # 15
    (-115.272, 170.7461, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5390048A/embodiment-2")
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
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
