"""Telephoto lens, 16 elements, 490 mm, f/4.12. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (239.937, 10.05, 1.59349),  # 1
    (7608.704, 143.66, None),
    (92.48, 11.58, 1.43387),
    (-608.676, 0.07, None),
    (-572.992, 1.85, 1.8061),  # 5
    (110.75, 0.15, None),
    (80.486, 7.96, 1.43387),
    (268.516, 29.41, None),
    (74.048, 3.77, 1.92286),
    (114.076, 0.15, None),  # 10
    (81.966, 2.1, 1.83481),
    (40.684, 10.1, 1.437),
    (211.722, 13.05, None),
    (INF, 3.76, None),
    (454.394, 1.6, 1.59522),  # 15
    (67.563, 42.53, None),
    (250.115, 1.3, 1.89286),
    (41.548, 4.42, 1.8061),
    (-259.897, 2.39, None),
    (69.73, 4.44, 1.6668),  # 20
    (-54.212, 1.3, 1.59522),
    (42.897, 3.59, None),
    (-112.462, 1.1, 1.7725),
    (66.134, 4.1, None),
    (75.201, 2.95, 1.76182),  # 25
    (-469.229, 31.57, None),
    (64.591, 4.29, 1.66565),
    (519.783, 1.5, 1.92286),
    (117.158, 4.99, None),
    (INF, 2.2, 1.51633),  # 30
    (INF, 59.59, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10718929B2/data-3")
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[28:-1])
print(json.dumps(out))
