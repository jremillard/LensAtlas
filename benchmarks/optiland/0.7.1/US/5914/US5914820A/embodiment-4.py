"""Zoom lens, 14 elements, 48.3 to 72.4 mm, f/2.5 to 2.97. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d16, d25
    1: (3.0, 24.092, 9.0, 12.778),
    2: (15.828, 12.158, 16.0, 12.7783),
    3: (31.192, 2.5, 21.0, 12.77833),
}


def rows(d6, d11, d16, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (139.986, 3.0, 1.67),  # 1
        (42.455, 10.0, None),
        (-523.335, 2.5, 1.67),
        (79.258, 0.1, None),
        (57.536, 8.0, 1.65446),  # 5
        (743.937, d6, None),
        (143.997, 6.0, 1.62041),
        (-98.339, 0.1, None),
        (78.103, 6.0, 1.67),
        (-86.259, 2.0, 1.80518),  # 10
        (475.767, d11, None),
        (39.05, 7.0, 1.71736),
        (-93.977, 2.0, 1.61293),
        (36.2, 7.0, None),
        (-94.05, 3.0, 1.70055),  # 15
        (48.54, d16, None),
        (-251.136, 3.0, 1.80518),
        (177.78, 11.0, 1.62041),
        (-52.396, 0.1, None),
        (124.493, 7.0, 1.62041),  # 20
        (-312.736, 0.1, None),
        (66.549, 6.0, 1.62041),
        (187.422, 5.0, None),
        (INF, 40.0, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5914820A/embodiment-4")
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
