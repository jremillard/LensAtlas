"""Projection zoom lens for microfilm, 62 to 88 mm, 8 lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (2.0, 2.5, 65.34),
    2: (13.612, 7.274, 48.95),
    3: (22.343, 14.528, 32.969),
}


def rows(d4, d13, d17):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (81.775, 1.63, 1.7859),  # 1
        (28.711, 5.71, None),
        (29.958, 2.59, 1.80518),
        (44.098, d4, None),
        (42.526, 3.0, 1.62041),  # 5
        (408.909, 0.2, None),
        (26.341, 4.0, 1.62041),
        (181.496, 2.84, None),
        (-104.409, 6.42, 1.71736),
        (21.83, 5.92, None),  # 10
        (INF, 1.5, None),
        (79.259, 4.4, 1.713),
        (-43.437, d13, None),
        (-80.793, 3.14, 1.7552),
        (-37.315, 4.22, None),  # 15
        (-32.134, 2.12, 1.72342),
        (-290.703, d17, None),
        (INF, 3.0, 1.5168),
        (INF, 0.0, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4934794A/embodiment-1")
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
out["f_group1"] = None  # this program cannot calculate it
out["f_group2"] = None  # this program cannot calculate it
out["f_group3"] = None  # this program cannot calculate it
print(json.dumps(out))
