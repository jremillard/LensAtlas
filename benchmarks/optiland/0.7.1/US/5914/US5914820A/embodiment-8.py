"""Zoom lens, 13 elements, 72.5 to 48.3 mm, f/2.97 to 2.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d16, d25
    1: (3.0, 27.02, 9.0, 10.012841),
    2: (14.021, 13.556, 18.0, 10.012438),
    3: (27.381, 2.5, 23.0, 10.012315),
}


def rows(d6, d11, d16, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (61.778, 3.0, 1.62041),  # 1
        (30.825, 12.0, None),
        (216.839, 2.5, 1.62041),
        (56.974, 0.1, None),
        (37.959, 8.0, 1.80518),  # 5
        (57.233, d6, None),
        (57.243, 2.0, 1.54072),
        (37.025, 2.0, None),
        (48.64, 8.0, 1.67),
        (-33.005, 2.0, 1.80518),  # 10
        (-68.624, d11, None),
        (48.268, 8.0, 1.77551),
        (-97.939, 2.0, 1.5168),
        (36.343, 8.0, None),
        (-79.997, 3.0, 1.7552),  # 15
        (56.233, d16, None),
        (-697.141, 3.0, 1.80518),
        (266.732, 12.0, 1.62041),
        (-59.377, 0.1, None),
        (259.666, 7.0, 1.62041),  # 20
        (-218.211, 0.1, None),
        (68.286, 9.0, 1.62041),
        (474.59, 5.0, None),
        (INF, 40.0, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5914820A/embodiment-8")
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
