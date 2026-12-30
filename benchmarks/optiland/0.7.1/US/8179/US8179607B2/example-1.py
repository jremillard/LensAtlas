"""Projection zoom lens, 17 elements, 1 to 1.29 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 0.05  # no value depends on it

POSITIONS = {  # d14, d19, d21, d22, d31, d35
    1: (0.616, 2.159, 0.1, 0.895, 0.05, -0.004881307),
    2: (0.455, 1.499, 0.922, 0.512, 0.432, -0.007071376),
    3: (0.38, 1.009, 1.486, 0.216, 0.729, -0.00918943),
}


def rows(d14, d19, d21, d22, d31, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (4.461, 0.333, 1.7725),  # 1
        (122.899, 0.008, None),
        (3.619, 0.1, 1.497),
        (1.793, 0.283, None),
        (5.13, 0.084, 1.497),  # 5
        (2.114, 0.417, None),
        (-3.026, 0.074, 1.8052),
        (-451.435, 0.248, None),
        (8.227, 0.241, 1.5174),
        (-2.803, 0.008, None),  # 10
        (8.67, 0.066, 1.497),
        (1.722, 0.272, None),
        (-2.401, 0.07, 1.497),
        (3.299, d14, None),
        (-3.495, 0.06, 1.801),  # 15
        (2.06, 0.291, 1.5955),
        (-2.29, 0.234, None),
        (3.023, 0.19, 1.6477),
        (-7.46, d19, None),
        (3.518, 0.145, 1.497),  # 20
        (-17.957, d21, None),
        (INF, d22, None),
        (2.606, 0.052, 1.5814),
        (1.656, 0.309, None),
        (-1.087, 0.058, 1.8348),  # 25
        (8.614, 0.233, 1.497),
        (-1.514, 0.006, None),
        (149.785, 0.316, 1.4388),
        (-1.6, 0.006, None),
        (10.527, 0.237, 1.497),  # 30
        (-2.366, d31, None),
        (3.187, 0.178, 1.497),
        (-29.588, 1.644, None),
        (INF, 1.541, 1.5163),
        (INF, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8179607B2/example-1")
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
