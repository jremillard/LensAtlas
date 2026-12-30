"""Zoom lens, 14 elements, 7.72 to 71.98 mm, f/1.2 to 1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.39  # no value depends on it

POSITIONS = {  # d5, d11, d13, d31
    1: (0.9, 41.5, 0.6, 10.379433),
    2: (24.1, 12.5, 6.3, 10.404312),
    3: (37.7, 3.8, 1.5, 10.414038),
}


def rows(d5, d11, d13, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (105.955, 1.7, 1.80518),  # 1
        (44.342, 10.99, 1.6968),
        (-3284.049, 0.1, None),
        (46.953, 5.49, 1.7725),
        (126.84, d5, None),  # 5
        (55.083, 1.2, 1.804),
        (10.379, 5.7, None),
        (-23.5121, 1.0, 1.7725),
        (43.897, 0.1, None),
        (24.986, 3.08, 1.846661),  # 10
        (-190.687, d11, None),
        (-27.911, 1.2, 1.696801),
        (-126.183, d13, None),
        (INF, 0.5, 1.51633),
        (INF, 4.0, None),  # 15
        (475.696, 5.0, 1.6968),
        (-31.3361, 0.1, None),
        (36.543, 4.64, 1.51633),
        (-275.7011, 0.1, None),
        (31.506, 4.03, 1.58913),  # 20
        (227.0991, 3.34, None),
        (-36.229, 1.2, 1.84666),
        (7990.647, 9.8, None),
        (39.196, 4.27, 1.56883),
        (-45.831, 0.1, None),  # 25
        (17.342, 1.2, 1.84666),
        (11.399, 4.93, None),
        (16.022, 3.55, 1.48749),
        (-2111.776, 1.0, None),
        (INF, 4.7, 1.49782),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5223979A/example-2")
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
