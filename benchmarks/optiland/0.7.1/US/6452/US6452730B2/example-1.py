"""Zoom lens, 7 elements, 30.744 to 77.6 mm, f/4.11 to 5.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d16
    1: (INF, 26.39918, 45.01049),
    2: (INF, 13.13282, 55.37483),
    3: (INF, 0.99969, 75.80736),
    4: (1027.7344, 28.53251, 45.01049),
    5: (1159.5785, 23.14567, 48.264),
    6: (2207.5389, 2.68257, 74.12448),
    7: (232.1795, 34.49918, 45.01049),
    8: (232.1795, 21.23282, 55.37483),
    9: (232.1795, 9.09969, 75.80736),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (29.9203, 1.6, 1.5168),  # 1
        (15.738, 8.0, None),
        (-255.1656, 1.5, 1.5168),
        (29.1813, 1.95, None),
        (22.5979, 3.3, 1.648311),  # 5
        (43.1243, d6, None),
        (27.1438, 3.5, 1.5168),
        (-64.2734, 1.0, None),
        (INF, 0.5, None),
        (20.7202, 5.05, 1.5168),  # 10
        (-5270.4566, 0.8, None),
        (-42.1766, 3.55, 1.7552),
        (20.5018, 1.4, None),
        (-166.1397, 2.7, 1.74),
        (-25.5209, 3.0, None),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6452730B2/example-1")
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
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_4"] = focus(lens)
out["m_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_5"] = focus(lens)
out["m_5"] = magnification(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
out["m_6"] = magnification(lens)
distance, *spaces = POSITIONS[7]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_7"] = focus(lens)
out["m_7"] = magnification(lens)
distance, *spaces = POSITIONS[8]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_8"] = focus(lens)
out["m_8"] = magnification(lens)
distance, *spaces = POSITIONS[9]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_9"] = focus(lens)
out["m_9"] = magnification(lens)
print(json.dumps(out))
