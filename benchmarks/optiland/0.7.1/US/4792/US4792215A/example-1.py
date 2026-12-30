"""Zoom lens, 7 elements, 36 to 68.5 mm, f/4.1. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14
    1: (38.826, 40.377568),
    2: (4.256, 59.987475),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (99.624, 1.98, 1.8061),  # 1
        (28.483, 3.806, None),
        (57.036, 1.88, 1.8044),
        (30.041, 2.645, None),
        (29.662, 5.459, 1.80518),  # 5
        (71.946, d6, None),
        (38.06, 3.583, 1.6935),
        (-134.118, 0.1, None),
        (21.7, 4.89, 1.6935),
        (225.222, 0.56, None),  # 10
        (-218.543, 6.04, 1.80518),
        (16.26, 6.682, None),
        (-256.292, 2.131, 1.64769),
        (-37.06, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4792215A/example-1")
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
