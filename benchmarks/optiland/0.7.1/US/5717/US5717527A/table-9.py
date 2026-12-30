"""Zoom lens, 18 elements, 82.4 to 194 mm, f/4.35 to 5.81. Optiland 0.7.1.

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
    1: (1.99577, 2.00099, 58.59474, 54.017051),
    2: (0.82666, 18.55398, 26.4058, 69.651934),
    3: (1.99584, 30.93451, 2.33063, 81.344876),
}


def rows(d10, d17, d22, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (95.6946, 2.5, 1.86074),  # 1
        (52.2106, 4.4, None),
        (123.9374, 7.4, 1.86074),
        (-123.9374, 2.5, None),
        (1338.4617, 1.8, 1.6172),  # 5
        (55.4141, 9.5, None),
        (-49.5438, 1.8, 1.80384),
        (-202.7933, 0.1, None),
        (111.6994, 4.0, 1.69895),
        (2627.6977, d10, None),  # 10
        (192.3418, 4.5, 1.7481),
        (-192.3418, 0.1, None),
        (146.354, 1.8, 1.78472),
        (50.833, 6.4, 1.64),
        (-20243.61, 0.1, None),  # 15
        (64.975, 4.1, 1.48749),
        (137.1326, d17, None),
        (63.6793, 1.6, 1.80411),
        (31.2961, 4.5, 1.80458),
        (64.8973, 2.9, None),  # 20
        (-151.6662, 1.6, 1.8041),
        (78.5544, d22, None),
        (INF, 1.0, None),
        (80.4808, 4.5, 1.6968),
        (-80.4808, 0.1, None),  # 25
        (29.2569, 11.8, 1.48749),
        (-52.5326, 1.4, 1.80384),
        (23.381, 4.5, 1.48749),
        (50.6888, 15.4, None),
        (121.1895, 6.4, 1.74077),  # 30
        (-35.5712, 5.2, None),
        (-29.7009, 1.4, 1.80411),
        (231.2567, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5717527A/table-9")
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
