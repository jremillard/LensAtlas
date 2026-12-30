"""Zoom lens, 10 elements, 100 to 198 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d10, d20
    1: (117.3, 142.219816),
    2: (50.48, 176.744309),
    3: (4.07, 224.126388),
}


def rows(d10, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (611.5508, 19.03, 1.6668),  # 1
        (-3225.81, 0.37, None),
        (685.484, 8.57, 1.72342),
        (83.8133, 51.13, None),
        (16791.25, 14.9, 1.60323),  # 5
        (-233.2258, 1.13, None),
        (-255.605, 6.69, 1.7725),
        (148.456, 4.03, None),
        (127.806, 19.56, 1.6727),
        (-4849.38, d10, None),  # 10
        (195.685, 11.98, 1.63854),
        (-728.024, 7.71, None),
        (98.956, 15.43, 1.51633),
        (348.297, 0.39, None),
        (94.968, 20.16, 1.51633),  # 15
        (189.552, 7.02, None),
        (-866.323, 15.1, 1.80518),
        (69.419, 9.07, None),
        (193.996, 21.37, 1.60323),
        (-139.032, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4329022A/example-4")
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
