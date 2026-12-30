"""Zoom lens, 15 elements, 36 to 131 mm, f/3.5 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14, d20, d27
    1: (1.4877, 18.4241, 14.6176, 51.61806),
    2: (8.4169, 13.8745, 12.2381, 59.76532),
    3: (14.9086, 9.7891, 9.8318, 68.00374),
    4: (21.2278, 5.6888, 7.6128, 75.76666),
    5: (25.61, 2.3771, 6.5423, 80.38509),
}


def rows(d6, d14, d20, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (318.856, 1.4, 1.80458),  # 1
        (68.12, 0.41, None),
        (73.705, 9.1, 1.62041),
        (-127.718, 0.1, None),
        (40.03, 4.7, 1.6228),  # 5
        (112.956, d6, None),
        (129.794, 1.3, 1.79668),
        (21.179, 3.0, None),
        (447.353, 5.2, 1.80458),
        (-19.155, 1.4, 1.79668),  # 10
        (731.585, 2.0, None),
        (-26.24, 1.5, 1.713),
        (19.928, 3.1, 1.79631),
        (307.158, d14, None),
        (93.587, 4.6, 1.5168),  # 15
        (-22.108, 1.1, None),
        (-20.084, 1.7, 1.80458),
        (-32.833, 0.1, None),
        (28.661, 4.1, 1.48749),
        (52.802, d20, None),  # 20
        (22.829, 5.6, 1.58913),
        (21.457, 3.7, None),
        (-121.765, 3.0, 1.5168),
        (-34.357, 0.2, None),
        (48.139, 7.8, 1.56384),  # 25
        (-17.863, 1.4, 1.79668),
        (-316.954, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5032013A/embodiment-4")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
