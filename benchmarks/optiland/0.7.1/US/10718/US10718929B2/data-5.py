"""Telephoto lens, 17 elements, 784 mm, f/5.8. Optiland 0.7.1.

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
    (240.726, 12.89, 1.618),  # 1
    (INF, 138.98, None),
    (114.535, 12.87, 1.43387),
    (-359.087, 0.18, None),
    (-332.929, 1.5, 1.8061),  # 5
    (117.7, 0.64, None),
    (87.931, 10.17, 1.43387),
    (505.314, 44.59, None),
    (82.41, 4.12, 1.89286),
    (139.657, 0.15, None),  # 10
    (102.973, 2.0, 1.7725),
    (44.474, 10.25, 1.43387),
    (164.169, 10.67, None),
    (INF, 3.94, None),
    (2771.562, 1.5, 1.60311),  # 15
    (81.493, 45.55, None),
    (135.371, 1.2, 1.89286),
    (36.458, 7.13, 1.6398),
    (-142.839, 3.59, None),
    (92.151, 4.92, 1.76182),  # 20
    (-64.477, 1.2, 1.72916),
    (44.366, 4.67, None),
    (-78.668, 1.2, 1.76385),
    (401.999, 2.82, None),
    (54.724, 4.09, 1.6727),  # 25
    (-248.815, 66.28, None),
    (-46.725, 1.2, 1.43875),
    (39.037, 8.98, 1.59551),
    (-31.547, 1.3, 1.92286),
    (-78.51, 8.46, None),  # 30
    (INF, 2.2, 1.51633),
    (INF, 66.02, None),  # 32
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10718929B2/data-5")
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
# From surface 30, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[29:-1])
print(json.dumps(out))
