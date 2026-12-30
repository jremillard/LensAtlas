"""Zoom lens, 15 elements, 70 to 243 mm, f/3.5 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d16, d26
    1: (1.74, 29.18, 2.88, 40.826386),
    2: (28.99, 16.82, 1.05, 55.021775),
    3: (50.43, 0.74, 7.67, 64.465685),
}


def rows(d5, d11, d16, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (183.369, 1.7, 1.7495),  # 1
        (69.47, 8.5, 1.48749),
        (-616.15, 0.2, None),
        (84.464, 8.0, 1.48749),
        (-361.706, d5, None),  # 5
        (-223.202, 2.3, 1.69895),
        (-93.948, 0.9, 1.79668),
        (45.471, 5.7, None),
        (-35.786, 0.9, 1.58913),
        (68.805, 4.0, 1.90837),  # 10
        (-265.274, d11, None),
        (154.694, 3.8, 1.53172),
        (-105.111, 0.2, None),
        (87.068, 6.8, 1.4645),
        (-45.767, 1.5, 1.79504),  # 15
        (-163.454, d16, None),
        (55.18, 5.0, 1.6172),
        (-246.345, 3.9, None),
        (-374.49, 3.2, 1.4645),
        (-71.514, 1.4, None),  # 20
        (-72.192, 1.6, 1.80518),
        (-252.637, 46.2, None),
        (-22.726, 2.3, 1.713),
        (-41.204, 0.1, None),
        (155.945, 2.8, 1.64831),  # 25
        (-197.882, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4662724A/example-7")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
