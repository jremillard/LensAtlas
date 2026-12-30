"""Zoom lens, 18 elements, 82.4 to 194 mm, f/4.14 to 5.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d17, d22, d33
    1: (2.01116, 2.05261, 40.31604, 51.033637),
    2: (2.90403, 6.74308, 17.41585, 68.351351),
    3: (2.01106, 11.4557, 1.74949, 80.198875),
}


def rows(d10, d17, d22, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (89.1784, 2.5, 1.86074),  # 1
        (49.0701, 4.1, None),
        (106.7865, 8.1, 1.86074),
        (-106.7865, 0.5, None),
        (1559.0379, 1.8, 1.6172),  # 5
        (53.5159, 9.6, None),
        (-45.7095, 1.8, 1.79504),
        (-171.4311, 0.1, None),
        (100.4498, 3.6, 1.78472),
        (298.8453, d10, None),  # 10
        (123.6358, 5.0, 1.7481),
        (-123.6358, 0.1, None),
        (75.6267, 1.8, 1.78472),
        (31.3233, 7.5, 1.64),
        (284.6918, 0.1, None),  # 15
        (70.5329, 3.3, 1.48749),
        (401.6337, d17, None),
        (307.8626, 1.6, 1.80411),
        (21.1462, 5.4, 1.80458),
        (60.0066, 2.9, None),  # 20
        (-68.4511, 1.6, 1.80411),
        (179.6301, d22, None),
        (INF, 1.0, None),
        (163.235, 3.7, 1.6968),
        (-91.5164, 0.1, None),  # 25
        (27.283, 7.4, 1.48749),
        (-44.9905, 1.4, 1.80384),
        (32.311, 4.9, 1.48749),
        (260.2126, 15.6, None),
        (145.3796, 5.8, 1.74077),  # 30
        (-45.9845, 14.1, None),
        (-23.6299, 1.4, 1.80411),
        (-120.0792, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5920435A/table-8")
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
