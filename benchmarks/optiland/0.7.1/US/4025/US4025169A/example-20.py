"""Camera lens, 11 elements, 1 mm, f/1.3. Optiland 0.7.1.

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
    (2.8191, 0.138164, 1.62299),  # 1
    (1.60408, 0.398024, None),
    (4.87862, 0.332861, 1.6425),
    (-6.62313, 0.336934, None),
    (2.25473, 0.141277, 1.744),  # 5
    (0.79371, 0.543265, None),
    (-1.38496, 0.529119, 1.62004),
    (-2.7243, 0.038339, None),
    (10.56737, 0.178584, 1.6425),
    (-3.64117, 0.264594, None),  # 10
    (1.59675, 0.285969, 1.7847),
    (-56.84085, 0.408633, None),
    (-10.07983, 0.074812, 1.80518),
    (1.33822, 0.204165, None),
    (-9.53618, 0.068505, 1.7847),  # 15
    (1.18245, 0.396121, 1.713),
    (-2.5394, 0.002016, None),
    (2.68615, 0.209613, 1.6425),
    (-4.65915, 0.002016, None),
    (2.33476, 0.184984, 1.56384),  # 20
    (-7.91351, 1.53252, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025169A/example-20")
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
out["bf"] = focus(lens)
print(json.dumps(out))
