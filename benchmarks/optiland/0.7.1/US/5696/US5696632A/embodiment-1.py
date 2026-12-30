"""Zoom lens, 11 elements, 38.795 to 82.772 mm, f/4.1 to 9.0. Optiland 0.7.1.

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
    1: (2.1349, 4.2006, 2.7064, 14.739, 9.478017),
    2: (6.3366, 3.8697, 3.0373, 11.652, 15.554071),
    3: (9.6078, 3.5387, 3.3683, 9.2666, 21.832527),
    4: (12.149, 3.2077, 3.6993, 7.3793, 28.328781),
    5: (14.2714, 2.8767, 4.0303, 5.8978, 34.680185),
    6: (16.0553, 2.5457, 4.3613, 4.628, 41.430623),
    7: (17.5812, 2.2147, 4.6923, 3.5912, 48.061091),
    8: (18.9058, 1.8837, 5.0233, 2.7127, 54.721046),
}


def rows(d3, d9, d11, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (61.387, 4.27, 1.5186),  # 1
        (-40.1459, 1.26, 1.86074),
        (-65.682, d3, None),
        (-36.446, 1.13, 1.77279),
        (23.035, 0.88, None),  # 5
        (18.0899, 2.89, 1.72825),
        (-81.9223, 0.75, None),
        (-20.3912, 1.13, 1.77279),
        (-843.303, d9, None),
        (166.8174, 2.13, 1.5168),  # 10
        (-20.9749, d11, None),
        (INF, 2.26, None),
        (27.6028, 3.77, 1.56384),
        (-11.9399, 1.13, 1.80458),
        (-28.6707, d15, None),  # 15
        (-56.5292, 3.39, 1.80458),
        (-17.7056, 0.63, None),
        (-22.6944, 1.26, 1.79668),
        (-63.674, 3.77, None),
        (-13.283, 1.38, 1.77279),  # 20
        (-117.2884, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5696632A/embodiment-1")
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
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["bf_6"] = focus(lens)
table = rows(*POSITIONS[7])
lens = build(table)
out["f_7"] = focal_length(lens)
out["bf_7"] = focus(lens)
table = rows(*POSITIONS[8])
lens = build(table)
out["f_8"] = focal_length(lens)
out["bf_8"] = focus(lens)
print(json.dumps(out))
