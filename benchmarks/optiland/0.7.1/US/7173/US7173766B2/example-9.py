"""Projection zoom lens, 24 to 31 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17, d26, d31
    1: (11.1774, 2.2131, 1.27, 13.218),
    2: (0.4289, 7.153, 7.0796, 13.083),
}


def rows(d11, d17, d26, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (55.793, 6.5, 1.8042),  # 1
        (178.095, 0.2, None),
        (33.372, 1.6, 1.7725),
        (22.126, 7.7, None),
        (148.691, 1.5, 1.60311),  # 5
        (23.067, 10.0, None),
        (-41.51, 1.4, 1.497),
        (109.8, 0.0, None),
        (INF, 4.8, None),
        (-125.595, 5.0, 1.83481),  # 10
        (-55.879, d11, None),
        (40.772, 8.4, 1.64769),
        (-31.187, 1.0, 1.80518),
        (-82.137, 18.5, None),
        (47.721, 5.9, 1.4565),  # 15
        (-26.281, 1.0, 1.58913),
        (-42.046, d17, None),
        (-473.4, 2.0, 1.71736),
        (39.296, 5.1, None),
        (-18.15, 1.0, 1.7552),  # 20
        (53.074, 8.7, 1.60311),
        (-25.409, 0.2, None),
        (-358.4, 3.7, 1.7725),
        (-63.345, 0.2, None),
        (75.997, 4.4, 1.60311),  # 25
        (-3162.74, d26, None),
        (47.587, 5.5, 1.78472),
        (449.074, 0.8, None),
        (INF, 25.0, 1.58913),
        (INF, 3.0, 1.5168),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7173766B2/example-9")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
