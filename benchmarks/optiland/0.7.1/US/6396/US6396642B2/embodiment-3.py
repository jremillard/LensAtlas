"""Zoom lens, 10 elements, 4.95 to 10.99 mm, f/1.59 to 1.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d12, d21
    1: (19.5, 1.76, 4.72),
    2: (8.15, 4.57, 4.72),
    3: (2.87, 7.47, 4.72),
}


def rows(d4, d12, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (86.13, 1.0, 1.76056),  # 1
        (17.07, 3.55, None),
        (-92.54, 1.0, 1.71196),
        (22.89, d4, None),
        (36.7, 2.38, 1.81823),  # 5
        (-20.2, 1.36, None),
        (-10.86, 2.97, 1.81058),
        (29.8, 1.43, None),
        (74.0, 3.77, 1.80131),
        (-12.58, 0.1, None),  # 10
        (13.28, 2.92, 1.80505),
        (35.67, d12, None),
        (INF, 2.06, None),
        (-16.25, 2.51, 1.76572),
        (10.98, 1.57, None),  # 15
        (21.98, 2.75, 1.62906),
        (-11.9, 0.2, None),
        (14.35, 2.64, 1.50005),
        (-166.04, 0.0, None),
        (INF, 5.0, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6396642B2/embodiment-3")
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
