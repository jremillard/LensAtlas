"""Zoom lens, 17 elements, 28.8 to 102 mm, f/4.05. Optiland 0.7.1.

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

POSITIONS = {  # d5, d12, d15, d29
    1: (0.347, 13.196, 12.186, 38.357492),
    2: (10.882, 7.288, 7.559, 48.892321),
    3: (20.229, 3.783, 1.717, 58.240629),
}


def rows(d5, d12, d15, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (120.0, 1.1, 1.86074),  # 1
        (56.0, 9.8, 1.5186),
        (-335.0, 0.2, None),
        (39.38, 5.9, 1.7481),
        (145.652, d5, None),  # 5
        (133.863, 0.8, 1.90265),
        (16.68, 4.6, None),
        (250.0, 4.3, 1.80518),
        (-22.4, 0.8, 1.77279),
        (43.787, 0.2, None),  # 10
        (24.096, 1.5, 1.80518),
        (35.68, d12, None),
        (-18.97, 1.0, 1.6935),
        (31.0, 5.3, 1.79631),
        (-43.44, d15, None),  # 15
        (89.634, 3.4, 1.62041),
        (-71.095, 0.2, None),
        (70.847, 5.8, 1.56384),
        (-25.131, 0.9, 1.79504),
        (-63.76, 0.2, None),  # 20
        (28.913, 5.2, 1.4645),
        (-281.627, 6.6, None),
        (-179.055, 4.9, 1.90265),
        (28.281, 2.1, None),
        (183.0, 3.6, 1.51454),  # 25
        (-35.445, 0.2, None),
        (36.991, 8.0, 1.51118),
        (-21.003, 0.9, 1.78797),
        (-258.281, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4576445A/example-4")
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
