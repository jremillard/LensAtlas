"""Zoom lens, 13 elements, 100 to 282.8 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d20, d23
    1: (162.172, 13.745, 124.908996),
    2: (46.79, 83.638, 124.944146),
    3: (4.415, 156.22, 124.991076),
}


def rows(d9, d20, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (493.48, 22.6, 1.58913),  # 1
        (43207.35, 0.56, None),
        (271.1, 7.23, 1.804),
        (83.08, 36.24, None),
        (1141.79, 20.35, 1.63636),  # 5
        (-169.91, 5.28, 1.816),
        (348.65, 8.15, None),
        (134.93, 11.19, 1.84666),
        (216.32, d9, None),
        (193.19, 9.57, 1.6516),  # 10
        (-2225.65, 9.47, None),
        (104.05, 14.53, 1.6516),
        (300.97, 0.56, None),
        (101.53, 15.09, 1.6516),
        (286.37, 4.5, None),  # 15
        (-13040.32, 13.16, 1.84666),
        (-295.65, 5.62, 1.80518),
        (64.59, 10.12, None),
        (443.95, 11.21, 1.7495),
        (-197.19, d20, None),  # 20
        (-224.63, 4.88, 1.804),
        (-925.08, 17.63, 1.57501),
        (-166.38, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4647160A/example-8")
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
