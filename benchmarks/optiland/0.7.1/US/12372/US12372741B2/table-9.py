"""Telephoto lens, 22 elements, 779.97 mm, f/6.4. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (255.258, 9.091, 1.53775),  # 1
    (1685.759, 0.5, None),
    (138.346, 12.666, 1.433837),
    (418.938, 72.302, None),
    (177.08, 3.0, 1.883),  # 5
    (76.888, 13.971, 1.437001),
    (2084.544, 1.0, None),
    (95.651, 14.302, 1.437001),
    (-201.556, 2.8, 1.48749),
    (121.665, 9.654, None),  # 10
    (151.928, 5.707, 1.66382),
    (1406.765, 2.1, 1.90265),
    (183.823, 51.181, None),
    (-1678.708, 1.3, 1.48749),
    (76.764, 30.161, None),  # 15
    (INF, 19.548, None),
    (-279.837, 3.0, 1.48749),
    (-80.022, 1.5, None),
    (412.066, 3.5, 1.61266),
    (-55.502, 1.2, 1.59319),  # 20
    (63.474, 2.7, None),
    (-284.371, 1.2, 1.59349),
    (84.284, 2.0, None),
    (38.563, 7.2, 1.58144),
    (-69.15, 1.4, 1.59319),  # 25
    (285.565, 2.553, None),
    (348.792, 1.4, 1.92286),
    (31.874, 6.5, 1.62004),
    (-610.498, 9.22, None),
    (59.656, 9.0, 1.62004),  # 30
    (-34.04, 1.4, 1.59319),
    (549.515, 4.295, None),
    (-54.352, 1.4, 1.883),
    (60.916, 9.5, 1.737999),
    (-29.296, 1.4, 1.883),  # 35
    (-73.592, 79.80152, None),  # 36
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12372741B2/table-9")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
