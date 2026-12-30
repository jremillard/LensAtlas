"""Projection zoom lens, 19 elements, 1.522 to 1 mm, f/2.5 to 2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 25
EPD = 0.05  # no value depends on it

POSITIONS = {  # d10, d12, d16, d18, d25, d37, d43
    1: (0.259, 1.641, 0.96, 1.224, 1.206, 1.547, 0.014),
    2: (0.259, 2.533, 0.642, 0.666, 1.876, 0.86, 0.015),
    3: (0.259, 3.643, 0.052, 0.23, 2.349, 0.303, 0.015),
}


def rows(d10, d12, d16, d18, d25, d37, d43):
    """Surfaces 1 to 43: radius, thickness, index."""
    return [
        (4.44, 0.406, 1.5168),  # 1
        (45.136, 0.028, None),
        (4.002, 0.155, 1.72342),
        (2.02, 0.419, None),
        (6.503, 0.128, 1.497),  # 5
        (2.353, 0.35, None),
        (-1235.04, 0.111, 1.497),
        (3.502, 0.461, None),
        (-2.449, 0.107, 1.69895),
        (262.713, d10, None),  # 10
        (-4.159, 0.203, 1.6727),
        (-2.227, d12, None),
        (22.59, 0.101, 1.72825),
        (3.907, 0.055, None),
        (3.854, 0.273, 1.5168),  # 15
        (-4.966, d16, None),
        (4.674, 0.18, 1.8061),
        (-11.801, d18, None),
        (-3.812, 0.08, 1.497),
        (2.191, 0.592, None),  # 20
        (-2.448, 0.118, 1.437),
        (-7.779, 0.097, None),
        (4.671, 0.244, 1.54072),
        (-3.045, 0.114, None),
        (INF, d25, None),  # 25
        (-14.307, 0.162, 1.437),
        (-2.42, 0.095, None),
        (-1.962, 0.096, 1.8061),
        (INF, 0.097, None),
        (7.39, 0.249, 1.437),  # 30
        (-2.745, 0.135, None),
        (5.59, 0.232, 1.497),
        (-3.983, 0.028, None),
        (90.944, 0.094, 1.8061),
        (2.47, 0.137, None),  # 35
        (4.279, 0.211, 1.497),
        (-6.144, d37, None),
        (2.677, 0.293, 1.497),
        (-68.387, 0.511, None),
        (INF, 3.306, 1.5168),  # 40
        (INF, 0.142, None),
        (INF, 0.085, 1.48749),
        (INF, d43, None),  # 43
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9285574B2/example-2")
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
