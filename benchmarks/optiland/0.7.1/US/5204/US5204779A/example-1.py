"""Zoom lens, 20 elements, 10.4 to 99.86 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.52  # no value depends on it

POSITIONS = {  # d7, d12, d15, d35
    1: (1.49, 62.69, 2.15, 5.70047),
    2: (58.22, 6.69, 1.42, 5.703912),
}


def rows(d7, d12, d15, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (-696.661, 5.29, 1.81265),  # 1
        (172.951, 15.58, 1.60548),
        (-193.102, 0.23, None),
        (154.848, 8.76, 1.60548),
        (INF, 0.23, None),  # 5
        (66.583, 9.89, 1.60548),
        (141.636, d7, None),
        (87.651, 2.02, 1.71615),
        (22.618, 8.99, None),
        (-34.228, 2.02, 1.71615),  # 10
        (25.905, 7.01, 1.81265),
        (283.385, d12, None),
        (-33.968, 1.55, 1.76651),
        (43.779, 3.83, 1.81265),
        (INF, d15, None),  # 15
        (INF, 2.0, None),
        (-203.141, 4.38, 1.62286),
        (-38.467, 0.16, None),
        (180.909, 10.24, 1.5343),
        (-21.532, 1.5, 1.79012),  # 20
        (-40.37, 37.0, None),
        (-48.653, 4.29, 1.52555),
        (-26.499, 0.87, None),
        (-30.377, 1.4, 1.81077),
        (61.922, 6.98, 1.51825),  # 25
        (-36.37, 0.15, None),
        (70.337, 5.38, 1.48915),
        (-71.648, 1.5, None),
        (91.749, 5.3, 1.48915),
        (-44.345, 2.0, 1.88814),  # 30
        (-126.206, 0.15, None),
        (110.577, 3.76, 1.51825),
        (-110.577, 4.0, None),
        (INF, 50.0, 1.51825),
        (INF, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5204779A/example-1")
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
print(json.dumps(out))
