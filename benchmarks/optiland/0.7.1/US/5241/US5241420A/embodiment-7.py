"""Zoom lens, 16 elements, 36.17 to 131.51 mm, f/4.6 to 5.83. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d19, d27, d31
    1: (0.7, 15.568, 10.086, 4.637, 37.924841),
    2: (13.851, 8.046, 4.374, 16.62, 37.924015),
    3: (24.531, 0.95, 0.806, 27.328, 37.927721),
}


def rows(d5, d13, d19, d27, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (98.3186, 1.729, 1.80518),  # 1
        (47.6114, 5.572, 1.60311),
        (-450.6904, 0.14, None),
        (32.0255, 3.728, 1.497),
        (80.3075, d5, None),  # 5
        (55.6792, 1.0396, 1.726),
        (13.4642, 4.6595, None),
        (-48.08, 0.9704, 1.7725),
        (37.5274, 0.1474, None),
        (24.4363, 3.1493, 1.84666),  # 10
        (-62.7688, 0.8647, None),
        (-26.0611, 0.9394, 1.7725),
        (233946.4762, d13, None),
        (INF, 1.5966, None),
        (55.1811, 2.0852, 1.51821),  # 15
        (-44.2646, 0.1487, None),
        (33.4277, 3.8347, 1.54072),
        (-22.5857, 0.9985, 1.80518),
        (453.2581, d19, None),
        (50.5328, 2.5458, 1.74077),  # 20
        (-122.1906, 0.9597, None),
        (36.4823, 3.1796, 1.80518),
        (17.5146, 2.2036, None),
        (-128.7099, 1.9994, 1.48749),
        (-35.0634, 0.1375, None),  # 25
        (17.5864, 3.4828, 1.53113),
        (20.1248, d27, None),
        (129.5396, 3.3239, 1.60342),
        (-38.5744, 1.1529, None),
        (-31.5131, 1.4163, 1.79952),  # 30
        (-902.552, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5241420A/embodiment-7")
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
