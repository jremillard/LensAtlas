"""Projection zoom lens, 11 elements, 140.01 to 259.99 mm, f/3.9 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d14, d20
    1: (6.23, 37.7, 23.36, 185.4972),
    2: (20.52, 21.29, 15.87, 195.1096),
    3: (30.04, 2.99, 7.55, 212.2095),
}


def rows(d3, d8, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (91.696, 3.2, 1.81265),  # 1
        (50.219, 12.79, 1.62689),
        (-590.691, d3, None),
        (-706.949, 2.2, 1.71615),
        (72.496, 3.93, None),  # 5
        (-224.446, 2.2, 1.60548),
        (46.077, 4.87, 1.85501),
        (119.532, d8, None),
        (162.095, 3.81, 1.69979),
        (-333.989, 0.2, None),  # 10
        (83.83, 5.42, 1.71615),
        (208.463, 4.39, None),
        (-73.865, 2.5, 1.76859),
        (-944.471, d14, None),
        (290.201, 2.5, 1.85501),  # 15
        (148.542, 2.73, None),
        (-382.859, 4.13, 1.69979),
        (-93.367, 0.2, None),
        (-607.675, 4.47, 1.69979),
        (-99.475, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5227919A/example-4")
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
print(json.dumps(out))
