"""Zoom lens, 11 elements, 29 to 48.3 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # d8, d21
    1: (31.04, 37.60853),
    2: (0.81, 51.06008),
}


def rows(d8, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (136.89, 4.3, 1.8044),  # 1
        (493.22, 0.1, None),
        (102.53, 2.3, 1.79952),
        (23.11, 10.36, None),
        (-191.0, 1.9, 1.61272),  # 5
        (38.98, 1.6, None),
        (35.87, 4.9, 1.8044),
        (490.18, d8, None),
        (53.95, 3.2, 1.6968),
        (-141.55, 2.7, None),  # 10
        (30.36, 6.78, 1.6968),
        (-36.77, 3.37, 1.7432),
        (-130.49, 2.5, None),
        (-37.62, 1.93, 1.7495),
        (34.22, 1.7, None),  # 15
        (301.36, 1.69, 1.80518),
        (41.2, 1.79, None),
        (-71.62, 2.31, 1.6779),
        (-32.95, 0.1, None),
        (129.72, 3.8, 1.51633),  # 20
        (-25.74, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4603948A/embodiment-4")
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
