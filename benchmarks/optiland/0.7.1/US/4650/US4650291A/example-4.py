"""Zoom lens, 16 elements, 81.57 to 195.96 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d13, d27
    1: (3.04, 37.29, 8.98, 45.643737),
    2: (25.34, 22.95, 3.72, 45.643652),
    3: (39.38, 1.26, 13.06, 45.644352),
}


def rows(d5, d10, d13, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (253.45, 3.0, 1.80518),  # 1
        (91.71, 7.1, 1.58913),
        (-171.64, 0.12, None),
        (76.21, 4.0, 1.58913),
        (189.71, d5, None),  # 5
        (-297.1, 1.65, 1.713),
        (60.5, 3.42, None),
        (-73.78, 1.65, 1.713),
        (38.47, 4.1, 1.80518),
        (281.86, d10, None),  # 10
        (101.41, 1.7, 1.64769),
        (34.35, 6.2, 1.58913),
        (-131.0, d13, None),
        (INF, 1.83, None),
        (45.99, 6.0, 1.51823),  # 15
        (-75.87, 1.0, 1.72342),
        (148.29, 0.15, None),
        (42.34, 3.8, 1.51835),
        (364.18, 8.6, None),
        (19.23, 2.0, 1.68893),  # 20
        (16.4, 19.5, None),
        (107.65, 1.8, 1.84666),
        (-419.91, 1.8, 1.7725),
        (33.49, 17.5, None),
        (48.88, 3.9, 1.618),  # 25
        (-1183.49, 1.1, 1.7552),
        (170.07, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4650291A/example-4")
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
