"""Zoom lens for a projector, telecentric to the panel, 6 elements, 76 to 111 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d6, d10, d12, d13
    1: (49.5327, 17.72562, 5.2085, 0.1, 37.2096, 231.6704),
    2: (48.03719, 13.38555, 18.25409, 0.29718, 29.8024, 231.0945),
    3: (46.75845, 9.48172, 30.17917, 0.41755, 22.9395, 230.752),
    4: (45.74699, 6.05585, 41.00009, 0.49469, 16.3677, 230.6389),
    5: (45.0, 3.0532, 51.1668, 0.5564, 10.0, 230.4158),
}


def rows(d4, d6, d10, d12, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (2192.98402, 4.332397104, 1.588497),  # 1
        (-57.43703613, 0.1, None),
        (81.95768716, 4.395227763, 1.529493),
        (-217.3088058, d4, None),
        (-550.948903, 3.189600097, 1.629112),  # 5
        (96.3860549, d6, None),
        (-24.02987916, 10.0, 1.755201),
        (232.3916239, 2.498801769, None),
        (-94.69522482, 5.707569444, 1.633003),
        (-35.72071091, d10, None),  # 10
        (189.2260616, 10.0, 1.698835),
        (-45.01754526, d12, None),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7130131B2/embodiment-3")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table)
out["f_4"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table)
out["f_5"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_5"] = focus(lens)
print(json.dumps(out))
