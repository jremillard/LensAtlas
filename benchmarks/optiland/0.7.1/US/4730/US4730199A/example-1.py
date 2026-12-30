"""Zoom lens for a small reflex camera, 36.3 to 102 mm. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d23, d24, d30
    1: (1.79, 18.86, 0.32, 1.2, 17.313),
    2: (7.66, 12.99, 2.22, 4.0, 17.2902),
    3: (13.23, 7.42, 4.43, 7.2, 17.2196),
    4: (19.18, 1.47, 6.77, 10.7, 17.0833),
}


def rows(d5, d13, d23, d24, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (231.69, 2.25, 1.80518),  # 1
        (60.86, 7.86, 1.60311),
        (-113.75, 0.12, None),
        (33.0, 4.0, 1.60311),
        (65.0, d5, None),  # 5
        (180.32, 1.2, 1.804),
        (16.04, 4.92, None),
        (-44.41, 1.15, 1.83481),
        (66.9, 0.23, None),
        (30.47, 4.5, 1.80518),  # 10
        (-34.74, 0.67, None),
        (-22.94, 1.15, 1.804),
        (-82.09, d13, None),
        (INF, 1.0, None),
        (85.0, 2.42, 1.6516),  # 15
        (-103.53, 0.1, None),
        (35.62, 2.98, 1.72),
        (189.21, 0.1, None),
        (18.15, 7.59, 1.54072),
        (-140.51, 2.46, 1.84665),  # 20
        (14.94, 3.22, None),
        (52.19, 2.9, 1.59551),
        (-39.09, d23, None),
        (INF, d24, None),
        (INF, 18.0, 1.51633),  # 25
        (INF, 2.5, None),
        (INF, 4.7, None),
        (-34.86, 1.3, 1.883),
        (83.9, 8.5, 1.56732),
        (-25.81, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4730199A/example-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["fa"] = None  # this program cannot calculate it
out["fb"] = None  # this program cannot calculate it
out["fc"] = None  # this program cannot calculate it
out["fd"] = None  # this program cannot calculate it
print(json.dumps(out))
