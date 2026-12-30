"""Projection lens, 15 elements, 42.4 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (108.273, 2.4, 1.62299),  # 1
    (38.011, 8.834, None),
    (-648.29, 4.29, 1.7433),
    (-73.127, 7.166, None),
    (INF, 1.8, 1.58913),  # 5
    (36.735, 12.253, None),
    (-30.275, 1.8, 1.62299),
    (-79.183, 3.648, None),
    (-456.655, 2.0, 1.62004),
    (64.469, 0.01, None),  # 10
    (64.469, 8.179, 1.6968),
    (-48.596, 1.558, None),
    (85.737, 4.603, 1.58913),
    (-168.973, 36.958, None),
    (INF, 6.508, None),  # 15
    (-102.216, 1.8, 1.58913),
    (40.278, 5.039, None),
    (50.357, 4.254, 1.7552),
    (-1343.602, 4.129, None),
    (-214.698, 2.0, 1.6727),  # 20
    (58.25, 8.241, None),
    (74.724, 6.908, 1.497),
    (-74.724, 9.705, None),
    (75.375, 7.727, 1.497),
    (-75.375, 2.998, None),  # 25
    (-90.075, 2.2, 1.8061),
    (57.072, 4.947, None),
    (136.801, 6.432, 1.497),
    (-73.054, 0.3, None),
    (61.236, 7.331, 1.497),  # 30
    (-155.644, 9.5, None),
    (INF, 70.0, 1.5168),
    (INF, 3.0, None),
    (INF, 3.0, 1.50847),
    (INF, 2.8534, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8345357B2/comparison-example-3")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
