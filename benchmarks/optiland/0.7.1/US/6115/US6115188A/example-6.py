"""Telephoto lens, 16 elements, 294.59 mm, f/2.9. Optiland 0.7.1.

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
    (109.004, 20.0, 1.43875),  # 1
    (-337.044, 7.68, None),
    (120.763, 10.68, 1.496999),
    (1437.484, 3.4, None),
    (-357.888, 4.5, 1.834807),  # 5
    (162.77, 2.19, None),
    (66.497, 12.0, 1.496999),
    (213.508, 8.57, None),
    (78.563, 4.3, 1.783),
    (46.466, 11.47, None),  # 10
    (70.759, 6.0, 1.805177),
    (111.421, 12.46, None),
    (223.657, 6.4, 1.846659),
    (-95.192, 2.2, 1.873996),
    (74.016, 34.25, None),  # 15
    (INF, 0.15, None),
    (95.372, 1.8, 1.846658),
    (39.225, 8.0, 1.788001),
    (-317.147, 1.0, None),
    (85.813, 4.81, 1.846658),  # 20
    (-148.467, 1.7, 1.693501),
    (39.654, 4.31, None),
    (-109.978, 1.65, 1.772499),
    (70.657, 2.5, None),
    (92.243, 5.09, 1.743198),  # 25
    (-82.526, 1.65, 1.846658),
    (-545.554, 0.15, None),
    (70.252, 4.0, 1.772499),
    (221.586, 10.0, None),
    (INF, 2.0, 1.51633),  # 30
    (INF, 74.680464, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6115188A/example-6")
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
