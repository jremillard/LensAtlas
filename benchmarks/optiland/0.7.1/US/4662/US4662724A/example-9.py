"""Zoom lens, 14 elements, 70 to 243 mm, f/3.5 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d16, d24
    1: (1.05, 29.08, 3.55, 41.020939),
    2: (29.39, 16.16, 1.18, 56.324194),
    3: (49.74, 1.09, 7.37, 65.176491),
}


def rows(d5, d11, d16, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (183.317, 2.3, 1.7495),  # 1
        (69.451, 8.2, 1.48749),
        (-615.521, 0.2, None),
        (83.82, 7.5, 1.48749),
        (-373.936, d5, None),  # 5
        (-434.886, 2.2, 1.58144),
        (-108.061, 1.2, 1.78797),
        (41.33, 6.1, None),
        (-32.301, 1.2, 1.5168),
        (66.383, 3.6, 1.86074),  # 10
        (-288.359, d11, None),
        (156.12, 4.0, 1.53172),
        (-89.323, 0.2, None),
        (87.077, 6.8, 1.4645),
        (-45.772, 1.5, 1.79504),  # 15
        (-202.448, d16, None),
        (51.503, 7.6, 1.51823),
        (-73.065, 1.4, None),
        (-69.115, 1.8, 1.80518),
        (-129.144, 50.5, None),  # 20
        (-22.89, 2.3, 1.74443),
        (-39.701, 0.1, None),
        (211.61, 2.8, 1.64831),
        (-229.277, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4662724A/example-9")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
