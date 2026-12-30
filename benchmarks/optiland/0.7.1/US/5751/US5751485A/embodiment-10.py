"""Telephoto lens, 10 elements, 105 mm, f/2.86. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d6, d11
    1: (INF, 29.60251, 3.81331),
    2: (246.63, 27.91741, 37.51551),
    3: (143.21, 26.26181, 70.62801),
}


def rows(d6, d11):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (89.1351, 4.3, 1.6968),  # 1
        (-825.4576, 0.2, None),
        (34.325, 6.0, 1.6968),
        (84.7777, 2.0, None),
        (177.7491, 2.0, 1.62588),  # 5
        (26.8115, d6, None),
        (-30.2229, 2.0, 1.64831),
        (-2217.9336, 7.5, 1.6935),
        (-38.62, 0.2, None),
        (637.4222, 4.3, 1.72),  # 10
        (-68.9166, d11, None),
        (-78.6995, 3.5, 1.80458),
        (-53.1971, 13.2122, None),
        (-41.0458, 2.0, 1.79631),
        (219.6269, 1.5618, None),  # 15
        (179.0941, 4.5, 1.74443),
        (-80.8457, 1.0, None),
        (-107.7394, 1.5, 1.84042),
        (-148.5156, 39.682511, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5751485A/embodiment-10")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
