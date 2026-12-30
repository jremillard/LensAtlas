"""Zoom lens, 11 elements, 38.834 to 110.514 mm, f/4 to 8.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d15, d21
    1: (2.1349, 3.5163, 2.7628, 13.3197, 9.382414),
    2: (12.3653, 1.9043, 4.3748, 5.347, 30.8309),
    3: (17.5814, 1.0046, 5.2744, 1.6326, 49.9782),
}


def rows(d3, d9, d11, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (54.798, 3.767, 1.5186),  # 1
        (-44.5884, 1.507, 1.86074),
        (-78.7295, d3, None),
        (-54.9069, 1.256, 1.713),
        (24.4992, 1.005, None),  # 5
        (17.9303, 2.261, 1.7552),
        (96.514, 1.256, None),
        (-18.9385, 1.256, 1.7481),
        (-146.9549, d9, None),
        (353.864, 1.884, 1.62041),  # 10
        (-21.7044, d11, None),
        (INF, 1.884, None),
        (24.8823, 3.265, 1.53996),
        (-12.7472, 1.256, 1.80518),
        (-30.4725, d15, None),  # 15
        (-40.9609, 3.14, 1.80518),
        (-18.6, 1.407, None),
        (-24.1455, 1.256, 1.84042),
        (-45.4651, 3.365, None),
        (-13.2802, 1.507, 1.77279),  # 20
        (-78.332, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666229A/embodiment-25")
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
