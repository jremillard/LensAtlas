"""Zoom lens, 13 elements, 36 to 103 mm. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d24
    1: (0.277, 32.7848, 51.550083),
    2: (15.277, 16.267, 57.072337),
    3: (33.277, 1.058, 49.282132),
}


def rows(d6, d13, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (242.74901, 2.5, 1.80518),  # 1
        (74.19608, 1.78, None),
        (76.4552, 7.64, 1.618),
        (-191.93288, 0.15, None),
        (46.17825, 4.1, 1.6516),  # 5
        (104.75431, d6, None),
        (224.21886, 1.0, 1.7859),
        (29.9093, 2.61, None),
        (122.22262, 3.5, 1.80518),
        (-39.06172, 0.7, 1.883),  # 10
        (27.36909, 4.81, None),
        (32.70868, 1.65, 1.84666),
        (72.39283, d13, None),
        (38.52506, 4.0, 1.618),
        (320.6176, 0.15, None),  # 15
        (30.50763, 4.43, 1.618),
        (113.3606, 5.82, None),
        (-65.6631, 4.09, 1.69895),
        (28.16587, 4.04, None),
        (8990.92661, 3.41, 1.62041),  # 20
        (-33.3184, 1.17, None),
        (53.60101, 1.2, 1.5927),
        (33.95955, 5.78, 1.6968),
        (223.72286, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4380376A/example-2")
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
