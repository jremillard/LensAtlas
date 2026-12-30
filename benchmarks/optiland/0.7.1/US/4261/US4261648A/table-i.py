"""Zoom lens, 12 elements, 0.591 to 1.632 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.03  # no value depends on it

POSITIONS = {  # d6, d11, d13, d24
    1: (0.05, 1.031, 0.581, 0.6833451),
    2: (0.588, 0.725, 0.348, 0.6836148),
    3: (0.911, 0.179, 0.572, 0.6839077),
}


def rows(d6, d11, d13, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (6.386, 0.106, 1.805),  # 1
        (1.994, 0.143, None),
        (2.704, 0.305, 1.603),
        (-13.757, 0.006, None),
        (1.724, 0.373, 1.658),  # 5
        (-42.46, d6, None),
        (-72.759, 0.059, 1.713),
        (0.821, 0.165, None),
        (-2.395, 0.056, 1.589),
        (0.914, 0.149, 1.805),  # 10
        (2.836, d11, None),
        (2.091, 0.137, 1.517),
        (-11.609, d13, None),
        (INF, 0.28, None),
        (1.027, 0.211, 1.62),  # 15
        (-10.449, 0.006, None),
        (0.812, 0.137, 1.624),
        (1.684, 0.137, None),
        (-1.534, 0.14, 1.847),
        (0.773, 0.211, None),  # 20
        (-56.811, 0.165, 1.713),
        (-0.786, 0.006, None),
        (0.855, 0.118, 1.717),
        (2.356, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4261648A/table-i")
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
out["f_II"] = None  # this program cannot calculate it
print(json.dumps(out))
