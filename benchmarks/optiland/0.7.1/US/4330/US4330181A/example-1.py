"""Zoom lens, 13 elements, 52.03 to 194 mm, f/3.4 to 6.1. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d24
    1: (9.76, 35.61, 37.122738),
    2: (22.67, 22.7, 48.925236),
    3: (35.47, 9.9, 69.153233),
    4: (42.95, 2.42, 88.25179),
}


def rows(d6, d11, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (365.98, 2.0, 1.83481),  # 1
        (63.15, 3.2, None),
        (62.65, 8.04, 1.497),
        (-126.23, 0.1, None),
        (132.321, 4.11, 1.48749),  # 5
        (-272.005, d6, None),
        (-210.308, 1.4, 1.7725),
        (118.902, 3.1, None),
        (-44.722, 1.4, 1.755),
        (37.35, 3.8, 1.84666),  # 10
        (784.0, d11, None),
        (125.252, 1.4, 1.6398),
        (30.75, 5.51, 1.497),
        (-87.527, 0.1, None),
        (29.21, 5.21, 1.618),  # 15
        (142.289, 0.2, None),
        (58.125, 2.57, 1.618),
        (102.077, 2.6, None),
        (-160.0, 1.5, 1.84666),
        (-700.0, 24.13, None),  # 20
        (111.4, 3.29, 1.834),
        (-66.3, 2.64, None),
        (-23.37, 1.5, 1.883),
        (-111.4, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4330181A/example-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
