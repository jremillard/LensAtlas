"""Telephoto lens, 8 elements, 100 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d6, d11, d14
    1: (INF, 1.67, 14.99, 9.99, 44.708683),
    2: (890.893682, 0.24, 16.41, 0.32, 54.420847),
}


def rows(d2, d6, d11, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (47.604, 6.66, 1.589),  # 1
        (-1112.252, d2, None),
        (34.355, 7.77, 1.497),
        (3149.161, 0.06, None),
        (INF, 2.22, 1.785),  # 5
        (72.824, d6, None),
        (991.259, 1.39, 1.772),
        (22.317, 6.11, None),
        (-31.786, 4.44, 1.806),
        (-13.67, 1.39, 1.772),  # 10
        (-36.997, d11, None),
        (52.449, 1.39, 1.728),
        (28.378, 3.33, 1.772),
        (-376.983, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4726669A/example-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
