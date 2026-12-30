"""Zoom lens, 16 elements, 76.5 to 147 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d22, d25, d28
    1: (3.0, 44.8, 13.54, 10.18, 42.08126),
    2: (20.68, 26.42, 12.55, 11.17, 42.63696),
    3: (37.79, 1.5, 3.38, 20.34, 50.52209),
}


def rows(d8, d13, d22, d25, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (116.41, 7.69, 1.65159),  # 1
        (-1970.8, 0.1, None),
        (86.56, 7.43, 1.49782),
        (463.18, 6.5, None),
        (596.31, 3.5, 1.79504),  # 5
        (100.65, 1.0, None),
        (118.11, 5.0, 1.49782),
        (154.94, d8, None),
        (397.38, 3.77, 1.86074),
        (-131.48, 2.0, 1.64),  # 10
        (79.27, 6.19, None),
        (-71.22, 2.0, 1.6968),
        (213.21, d13, None),
        (INF, 1.8, None),
        (-193.53, 2.0, 1.79504),  # 15
        (115.26, 6.06, 1.74809),
        (-74.31, 0.1, None),
        (172.68, 3.5, 1.8041),
        (-228.79, 0.1, None),
        (42.8, 8.77, 1.67024),  # 20
        (-201.62, 2.99, 1.79504),
        (76.04, d22, None),
        (-159.38, 4.95, 1.68893),
        (-41.45, 2.23, 1.603),
        (41.63, d25, None),  # 25
        (121.12, 6.81, 1.8041),
        (-41.87, 2.0, 1.80518),
        (-96.55, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835282A/table-2")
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
