"""Zoom lens, 15 elements, 85 to 300.068 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d17, d26
    1: (2.86247, 81.89916, 10.0, 103.844094),
    2: (55.0739, 16.08578, 23.60195, 103.837793),
    3: (82.86247, 1.89916, 10.0, 103.8441),
}


def rows(d5, d10, d17, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (851.29, 3.0, 1.71736),  # 1
        (134.7, 8.4, 1.58913),
        (-268.54, 0.1, None),
        (113.92, 5.13, 1.58913),
        (333.4378, d5, None),  # 5
        (-6363.2, 1.5, 1.713),
        (69.346, 5.5, None),
        (-84.582, 1.5, 1.713),
        (68.95, 3.85, 1.80518),
        (-862.78373, d10, None),  # 10
        (148.55, 4.79, 1.58913),
        (-100.85, 0.1, None),
        (121.4, 3.61, 1.58913),
        (-325.41, 0.1, None),
        (130.43, 5.93, 1.58913),  # 15
        (-81.763, 3.0, 1.80518),
        (434.73656, d17, None),
        (-76.892, 4.22, 1.5927),
        (-27.911, 1.4, 1.63854),
        (-2572.2, 4.99, None),  # 20
        (23.328, 4.66, 1.58913),
        (37.162, 2.27, None),
        (109.0, 1.6, 1.67003),
        (25.256, 5.72, None),
        (-134.89, 3.5, 1.51633),  # 25
        (-35.31517, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3970367A/example-1")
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
