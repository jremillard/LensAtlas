"""Projection lens, 16 elements, 15.37 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.76  # no value depends on it

POSITIONS = {  # d12, d18, d33, d35
    1: (76.418, 29.981, 3.978, 9.845471),
    2: (75.318, 31.08, 3.45, 9.850086),
    3: (75.018, 31.381, 3.299, 9.851145),
}


def rows(d12, d18, d33, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (103.779, 5.8, 1.78472),  # 1
        (65.775, 18.1, None),
        (158.849, 4.4, 1.497),
        (75.613, 14.5, None),
        (405.447, 12.8, 1.58913),  # 5
        (-163.568, 1.0, None),
        (294.509, 3.5, 1.497),
        (60.801, 13.8, None),
        (-396.87, 3.5, 1.497),
        (85.754, 1.0, None),  # 10
        (51.094, 12.2, 1.7495),
        (66.005, d12, None),
        (14684.672, 5.3, 1.618),
        (38.696, 1.0, None),
        (51.369, 12.0, 1.71736),  # 15
        (109.984, 21.8, None),
        (226.742, 4.3, 1.497),
        (126.175, d18, None),
        (INF, 15.6, None),
        (80.27, 6.6, 1.64769),  # 20
        (1067.34, 18.5, None),
        (-414.593, 8.0, 1.497),
        (-37.826, 1.0, None),
        (-37.398, 3.5, 1.6968),
        (-77.336, 31.0, None),  # 25
        (100.586, 5.1, 1.834),
        (65.686, 1.9, None),
        (114.898, 11.0, 1.4565),
        (-31.889, 0.2, None),
        (-31.868, 3.2, 1.834),  # 30
        (-74.308, 0.2, None),
        (158.251, 8.7, 1.497),
        (-62.224, d33, None),
        (INF, 93.5, 1.5168),
        (INF, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7317582B2/example-8")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
