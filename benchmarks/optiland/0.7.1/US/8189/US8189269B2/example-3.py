"""Zoom lens, 17 elements, 206 to 485 mm, f/3.92 to 5.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d24, d29
    1: (69.017, 38.601, 2.0, 26.981, 47.013919),
    2: (99.752, 28.096, 5.986, 17.61, 62.701208),
    3: (124.91, 0.4, 48.891, 2.0, 63.197682),
}


def rows(d5, d13, d19, d24, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (206.4295, 2.2, 1.882997),  # 1
        (118.8362, 9.2593, 1.49782),
        (736.0691, 0.2, None),
        (125.9346, 10.4209, 1.456),
        (-2048.5213, d5, None),  # 5
        (-271.5836, 2.0, 1.698947),
        (-138.1248, 4.0, None),
        (-635.5274, 2.1397, 1.59551),
        (-134.8098, 1.5, 1.882997),
        (194.2742, 5.2488, None),  # 10
        (-59.421, 1.5, 1.882997),
        (134.2058, 4.0091, 1.84666),
        (-123.7939, d13, None),
        (119.9455, 8.0, 1.743997),
        (-166.0361, 1.1752, None),  # 15
        (62.3217, 6.071, 1.717004),
        (-263.5052, 1.5018, 1.90366),
        (59.7305, 6.4358, None),
        (INF, d19, None),
        (138.8635, 3.0034, 1.658441),  # 20
        (-385.4491, 0.2, None),
        (70.556, 5.4227, 1.5168),
        (-101.2001, 1.5, 1.90366),
        (-1083.1653, d24, None),
        (47.5908, 1.6, 1.882997),  # 25
        (29.1167, 22.1429, None),
        (-141.7167, 2.2825, 1.7859),
        (27.8192, 8.0, 1.90366),
        (419.8714, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8189269B2/example-3")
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
