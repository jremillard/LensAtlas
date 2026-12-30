"""Microfilm reader zoom lens 36.7 to 73.4 mm, 12 to 24 times. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13
    1: (27.896, 46.409),
    2: (2.0, 72.403),
}


def rows(d6, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-89.628, 1.2, 1.834),  # 1
        (24.806, 0.98, None),
        (-64.012, 1.2, 1.834),
        (-297.992, 2.55, None),
        (43.005, 2.1, 1.74077),  # 5
        (-69.773, d6, None),
        (97.97, 2.2, 1.7725),
        (-76.2, 0.11, None),
        (19.253, 7.99, 1.48749),
        (-29.94, 6.9, 1.64769),  # 10
        (17.797, 1.26, None),
        (691.83, 1.8, 1.7725),
        (-45.909, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4743102A/example-1")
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
print(json.dumps(out))
