"""Zoom lens, 15 elements, 11.7 to 70 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.58  # no value depends on it

POSITIONS = {  # d5, d10, d12, d28
    1: (1.192, 26.433, 5.078, 17.095275),
    2: (16.901, 7.757, 8.044, 17.096127),
    3: (26.686, 4.842, 1.174, 17.096638),
}


def rows(d5, d10, d12, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (91.892, 2.0, 1.80518),  # 1
        (42.451, 9.5, 1.58913),
        (-238.445, 0.2, None),
        (36.485, 7.24, 1.58913),
        (151.406, d5, None),  # 5
        (99.396, 0.9, 1.6968),
        (14.933, 4.55, None),
        (-24.269, 0.8, 1.6968),
        (19.89, 3.2, 1.80518),
        (249.966, d10, None),  # 10
        (-20.788, 0.95, 1.48749),
        (-157.715, d12, None),
        (-219.488, 2.9, 1.58913),
        (-26.578, 0.1, None),
        (79.647, 2.25, 1.58913),  # 15
        (-162.082, 3.43, None),
        (21.365, 4.35, 1.58913),
        (-2006.826, 0.3, None),
        (46.053, 2.3, 1.5168),
        (74.384, 1.67, None),  # 20
        (-51.211, 1.28, 1.80518),
        (359.565, 10.1, None),
        (-280.177, 1.03, 1.80518),
        (19.987, 2.95, None),
        (47.128, 2.8, 1.6968),  # 25
        (-27.014, 0.15, None),
        (17.691, 2.23, 1.6968),
        (43.155, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4699474A/embodiment-8")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
