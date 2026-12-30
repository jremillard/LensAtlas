"""Zoom lens, 13 elements, 103 to 197 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d23
    1: (1.97, 17.8, 4.0, 50.531135),
    2: (17.97, 9.66, 1.47, 50.520527),
    3: (26.21, 1.64, 4.0, 50.517724),
}


def rows(d5, d12, d15, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (109.46, 2.3, 1.80518),  # 1
        (59.49, 7.0, 1.618),
        (-1037.84, 0.15, None),
        (110.78, 4.0, 1.618),
        (-1888.22, d5, None),  # 5
        (-256.99, 2.0, 1.7725),
        (113.61, 5.54, None),
        (-121.66, 3.9, 1.84666),
        (-30.8, 1.5, 1.6968),
        (234.21, 1.86, None),  # 10
        (-55.78, 1.36, 1.6968),
        (199.81, d12, None),
        (126.42, 6.8, 1.6583),
        (-28.53, 1.5, 1.84666),
        (-55.96, d15, None),  # 15
        (INF, 1.5, None),
        (49.8, 7.0, 1.58904),
        (-87.1, 1.9, 1.841),
        (3540.44, 51.02, None),
        (86.07, 4.0, 1.57845),  # 20
        (-353.4, 5.98, None),
        (-34.68, 2.0, 1.72),
        (-113.86, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4618220A/example-1")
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
