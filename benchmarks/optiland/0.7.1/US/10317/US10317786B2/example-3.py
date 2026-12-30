"""Projection zoom lens, 31 elements, 13.898 to 18.172 mm, f/2.444 to 2.565. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 52
EPD = 0.69  # no value depends on it

POSITIONS = {  # d39, d45, d51, d64
    1: (58.812, 27.797, 3.083, 4.0),
    2: (54.091, 15.546, 11.6, 12.455),
    3: (52.248, 2.0, 17.275, 22.169),
}


def rows(d39, d45, d51, d64):
    """Surfaces 1 to 70: radius, thickness, index."""
    return [
        (103.168, 7.9, 1.6968),  # 1
        (70.921, 11.157, None),
        (85.761, 6.6, 1.80518),
        (60.22, 14.259, None),
        (85.647, 16.232, 1.834),  # 5
        (292.247, 2.192, None),
        (51.982, 3.9, 1.90366),
        (28.0, 10.025, None),
        (60.655, 2.9, 1.84666),
        (25.616, 16.427, None),  # 10
        (-32.708, 1.9, 1.91082),
        (243.416, 13.954, None),
        (-77.913, 5.785, 1.72916),
        (-46.983, 0.3, None),
        (3061.669, 10.903, 1.437),  # 15
        (-41.355, 11.379, None),
        (79.183, 6.988, 1.78472),
        (-217.019, 8.411, None),
        (INF, 40.0, 1.5168),
        (INF, 5.588, None),  # 20
        (-36.083, 2.0, 1.90366),
        (96.444, 3.837, None),
        (115.687, 9.233, 1.437),
        (-31.913, 0.3, None),
        (49.975, 9.487, 1.437),  # 25
        (-89.701, 1.738, None),
        (190.681, 2.778, 1.90366),
        (41.106, 2.094, None),
        (38.798, 11.968, 1.437),
        (-80.011, 0.3, None),  # 30
        (69.463, 7.994, 1.497),
        (-131.816, 6.386, None),
        (-38.983, 2.7, 1.60342),
        (50.024, 13.89, None),
        (125.932, 10.45, 1.80518),  # 35
        (-102.854, 30.797, None),
        (60.912, 7.29, 1.80809),
        (94.527, 8.948, None),
        (INF, d39, None),
        (-166.927, 7.706, 1.90366),  # 40
        (-67.22, 28.584, None),
        (-42.827, 2.5, 1.65844),
        (-144.938, 3.817, None),
        (-65.266, 6.607, 1.6968),
        (-40.277, d45, None),  # 45
        (947.335, 4.924, 1.91082),
        (-95.757, 11.662, None),
        (-43.641, 1.9, 1.80518),
        (-80.17, 1.478, None),
        (-143.575, 4.667, 1.48749),  # 50
        (-43.655, d51, None),
        (INF, 8.568, None),
        (-38.795, 1.5, 1.72916),
        (68.421, 12.003, None),
        (62.681, 8.842, 1.437),  # 55
        (-44.175, 2.395, None),
        (462.303, 7.386, 1.497),
        (-54.545, 8.797, None),
        (-33.648, 2.2, 1.6968),
        (112.375, 3.781, None),  # 60
        (440.881, 8.115, 1.497),
        (-55.25, 0.712, None),
        (465.977, 9.862, 1.497),
        (-51.998, d64, None),
        (111.804, 7.483, 1.497),  # 65
        (-510.777, 15.376, None),
        (INF, 85.0, 1.5168),
        (INF, 5.0, None),
        (INF, 3.0, 1.48749),
        (INF, 1.5, None),  # 70
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10317786B2/example-3")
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
