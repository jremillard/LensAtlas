"""Zoom lens, 19 elements, 150 to 600 mm, f/5.6. Optiland 0.7.1.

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

POSITIONS = {  # d14, d19, d24, d34
    1: (1.107, 41.994, 116.208, 120.9824),
    2: (99.318, 29.69, 30.3, 120.9857),
    3: (149.127, 5.212, 4.969, 120.9851),
}


def rows(d14, d19, d24, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (340.018, 8.4, 1.48749),  # 1
        (-620.976, 0.2, None),
        (143.82, 8.25, 1.48749),
        (383.519, 29.02, None),
        (1280.48, 4.3, 1.8061),  # 5
        (227.437, 3.91, None),
        (370.0, 4.3, 1.8061),
        (183.549, 39.67, None),
        (372.5889, 7.14, 1.497),
        (-570.0, 0.2, None),  # 10
        (156.967, 6.21, 1.497),
        (467.72, 0.5, None),
        (584.81, 2.0, 1.51633),
        (304.076, d14, None),
        (-729.46, 1.5, 1.6425),  # 15
        (59.89, 8.1, None),
        (-64.992, 1.5, 1.6425),
        (64.283, 4.04, 1.80518),
        (2448.36, d19, None),
        (475.05, 4.41, 1.60311),  # 20
        (-75.81, 0.2, None),
        (126.668, 5.29, 1.48749),
        (-78.138, 1.5, 1.834),
        (INF, d24, None),
        (160.287, 2.76, 1.48749),  # 25
        (-304.29, 3.65, None),
        (49.894, 6.52, 1.497),
        (-268.81, 2.0, 1.59551),
        (77.01, 41.47, None),
        (-286.4, 1.5, 1.53375),  # 30
        (82.792, 2.19, None),
        (179.666, 1.5, 1.79952),
        (36.136, 4.55, 1.62004),
        (-119.715, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4110006A/example-5")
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
