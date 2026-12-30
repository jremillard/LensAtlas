"""Camera lens, 9 elements, 1 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.988, 0.05362, 1.623),  # 1
    (0.7849, 0.30053, None),
    (-10.757, 0.27752, 1.7031),
    (-3.0655, 0.00262, None),
    (0.9888, 0.0568, 1.7844),  # 5
    (0.584, 0.26857, None),
    (1.0145, 0.49112, 1.744),
    (-1.6585, 0.17648, 1.6401),
    (-1.1749, 0.07075, None),
    (1.544, 0.0729, 1.7013),  # 10
    (1.2392, 0.11513, None),
    (-0.7751, 0.04137, 1.8466),
    (2.2732, 0.06383, None),
    (-1.881, 0.12565, 1.729),
    (-0.6893, 0.00218, None),  # 15
    (4.9915, 0.15193, 1.7347),
    (-1.317666, 1.2587, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-14")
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
