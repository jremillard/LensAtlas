"""Zoom lens, 13 elements, 9.0879 to 71.9443 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 12
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d11, d18, d26
    1: (1.5, 38.4571, 11.0525, 13.15067),
    2: (23.4931, 16.4634, 8.3227, 15.88193),
    3: (38.4571, 1.5, 12.3498, 11.85119),
}


def rows(d5, d11, d18, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (85.3064, 2.0, 1.81264),  # 1
        (49.4318, 6.9893, 1.57098),
        (-493.3354, 0.1, None),
        (44.4729, 5.0402, 1.57098),
        (159.9973, d5, None),  # 5
        (534.2111, 1.2, 1.60548),
        (13.2125, 5.5523, None),
        (-24.0097, 1.2, 1.60548),
        (44.417, 0.15, None),
        (28.2387, 2.5673, 1.84281),  # 10
        (124.0326, d11, None),
        (INF, 1.0, None),
        (-161.4478, 3.5017, 1.88814),
        (-42.452, 9.0158, None),
        (15.5014, 2.4985, 1.43985),  # 15
        (2063.2815, 1.3557, None),
        (-29.4506, 1.0, 1.85649),
        (92.3301, d18, None),
        (73.9904, 6.9228, 1.59446),
        (-22.6637, 0.1475, None),  # 20
        (26.7146, 2.4984, 1.82017),
        (-428.2264, 1.7902, None),
        (-29.2516, 1.5, 1.85504),
        (-147.214, 2.0, None),
        (INF, 5.0, 1.51825),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5870231A/embodiment-8")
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
