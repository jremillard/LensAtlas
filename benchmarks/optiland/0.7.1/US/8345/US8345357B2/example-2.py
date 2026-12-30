"""Projection lens, 14 elements, 28.8 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (65.15, 10.902, 1.6515969),  # 1
    (451.927, 0.2, None),
    (100.947, 4.553, 1.4969993),
    (34.292, 11.954, None),
    (-2030.126, 3.044, 1.4969993),  # 5
    (33.845, 9.203, None),
    (-81.997, 2.449, 1.4969993),
    (49.841, 6.578, None),
    (-121.807, 5.742, 1.6515969),
    (-42.042, 36.852, None),  # 10
    (36.014, 5.428, 1.45847),
    (-43.472, 0.2, None),
    (INF, 3.968, None),
    (-31.205, 1.574, 1.5182289),
    (31.884, 1.717, None),  # 15
    (29.048, 6.601, 1.45847),
    (-31.093, 6.181, None),
    (-22.62, 1.55, 1.5182289),
    (39.739, 2.297, None),
    (44.319, 7.292, 1.4969993),  # 20
    (-31.951, 2.983, None),
    (149.24, 5.021, 1.4969993),
    (-38.008, 4.586, None),
    (-26.818, 1.947, 1.5182289),
    (33.329, 3.221, None),  # 25
    (43.691, 6.795, 1.4969993),
    (-50.901, 11.275, None),
    (51.07, 4.442, 1.4969993),
    (-802.672, 7.66, None),
    (INF, 30.0, 1.5168),  # 30
    (INF, 3.0, None),
    (INF, 3.0, 1.50847),
    (INF, 1.7878, None),  # 33
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8345357B2/example-2")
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
