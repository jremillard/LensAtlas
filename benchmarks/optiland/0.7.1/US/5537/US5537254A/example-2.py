"""Zoom lens, 5 elements, 19 to 37.04 mm, f/8 to 11.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.96  # no value depends on it

POSITIONS = {  # d4, d10
    1: (10.92, 10.15911),
    2: (5.871, 14.8457),
    3: (2.236, 21.42234),
}


def rows(d4, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (42.1746, 1.5, 1.62),  # 1
        (8.14434, 3.875, None),
        (8.4413, 1.732, 1.603),
        (10.3567, d4, None),
        (INF, 1.0, None),  # 5
        (9.69994, 4.758, 1.487),
        (-5.33844, 1.191, 1.724),
        (-10.8065, 13.014, None),
        (-6.32998, 1.2, 1.62),
        (-12.3027, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5537254A/example-2")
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
