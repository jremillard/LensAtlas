"""Zoom lens, 19 elements, 203 to 500.93 mm, f/5.6 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14, d23, d26, d30, d33
    1: (7.8, 48.87, 45.93, 21.43, 28.22, 38.743501),
    2: (93.6, 31.25, 45.36, 7.99, 24.28, 74.996056),
    3: (107.8, 14.64, 46.42, 3.0, 24.19, 96.354566),
}


def rows(d7, d14, d23, d26, d30, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (536.59, 4.83, 1.48749),  # 1
        (INF, 0.3, None),
        (251.106, 8.46, 1.497),
        (-1673.79, 61.51, None),
        (91.05, 12.15, 1.497),  # 5
        (-1226.452, 2.7, 1.6134),
        (100.224, d7, None),
        (624.33, 4.93, 1.84666),
        (-101.074, 1.6, 1.58267),
        (-8474.517, 0.82, None),  # 10
        (-225.063, 1.5, 1.83481),
        (107.177, 5.01, None),
        (-106.688, 1.5, 1.83481),
        (-376.854, d14, None),
        (49.123, 10.11, 1.497),  # 15
        (-99.75, 0.55, None),
        (167.936, 1.35, 1.7725),
        (29.139, 7.38, 1.54072),
        (362.505, 0.45, None),
        (108.905, 7.67, 1.51823),  # 20
        (-35.539, 1.3, 1.7725),
        (-596.731, 8.02, None),
        (INF, d23, None),
        (61.937, 1.3, 2.00069),
        (33.846, 4.68, 1.6134),  # 25
        (-84.841, d26, None),
        (-88.686, 1.48, 1.51742),
        (-70.843, 0.15, None),
        (206.943, 0.9, 1.59522),
        (29.471, d30, None),  # 30
        (-44.298, 1.3, 1.497),
        (46.471, 4.98, 1.72047),
        (-177.536, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12742953B2/example-2")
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
print(json.dumps(out))
