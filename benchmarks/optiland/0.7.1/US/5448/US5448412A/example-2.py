"""Zoom lens, 15 elements, 82 to 200 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # d7, d12, d17, d26
    1: (3.52, 42.17, 16.71, 46.415992),
    2: (47.58, 2.78, 12.04, 46.421288),
}


def rows(d7, d12, d17, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (105.166, 9.2, 1.497),  # 1
        (539.065, 0.6, None),
        (98.109, 4.0, 1.72825),
        (72.975, 27.0, None),
        (120.89, 9.0, 1.713),  # 5
        (-260.958, 3.3, 1.80518),
        (-4240.016, d7, None),
        (-583.1, 2.0, 1.7725),
        (59.703, 6.0, None),
        (-68.719, 2.0, 1.6968),  # 10
        (57.394, 5.6, 1.84666),
        (-7258.267, d12, None),
        (364.441, 4.0, 1.6968),
        (-138.922, 0.3, None),
        (449.689, 7.0, 1.6485),  # 15
        (-48.81, 2.2, 1.72047),
        (-309.014, d17, None),
        (54.738, 5.7, 1.497),
        (-897.175, 0.4, None),
        (30.423, 6.3, 1.48749),  # 20
        (118.369, 2.5, 1.80518),
        (65.559, 9.5, None),
        (97.853, 3.5, 1.804),
        (23.714, 36.5, None),
        (56.123, 6.0, 1.48749),  # 25
        (-166.084, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5448412A/example-2")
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
print(json.dumps(out))
