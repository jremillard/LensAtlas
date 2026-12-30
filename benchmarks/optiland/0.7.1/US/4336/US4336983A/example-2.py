"""Zoom lens, 14 elements, 9.433 to 46.134 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.47  # no value depends on it

POSITIONS = {  # d7, d12, d16, d29
    1: (4.605, 19.951, 7.298, 9.501051),
    2: (20.605, 9.136, 2.113, 9.501991),
    3: (22.505, 3.657, 5.692, 9.502953),
    4: (23.205, 0.541, 8.108, 9.503537),
}


def rows(d7, d12, d16, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (-132.964, 1.2, 1.8052),  # 1
        (47.729, 7.98, 1.5673),
        (-125.086, 1.96, None),
        (71.508, 6.29, 1.6968),
        (-114.888, 0.2, None),  # 5
        (34.212, 5.4, 1.6825),
        (81.805, d7, None),
        (363.049, 0.9, 1.6935),
        (12.195, 2.61, None),
        (-16.671, 0.9, 1.6935),  # 10
        (13.785, 2.79, 1.8051),
        (-7680.848, d12, None),
        (39.088, 0.9, 1.6476),
        (17.07, 0.54, None),
        (18.367, 3.78, 1.5163),  # 15
        (-30.864, d16, None),
        (INF, 7.5, 1.5163),
        (INF, 1.14, None),
        (INF, 2.5, None),
        (13.405, 4.64, 1.6667),  # 20
        (75.664, 2.24, None),
        (-22.095, 3.0, 1.8051),
        (33.763, 3.41, None),
        (125.654, 4.2, 1.6667),
        (-20.054, 0.3, None),  # 25
        (15.048, 2.99, 1.6584),
        (-35.23, 2.26, None),
        (-14.829, 0.8, 1.8051),
        (-78.15, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4336983A/example-2")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
