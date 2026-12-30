"""Zoom lens, 5 elements, 10 to 16 mm, f/5 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.5  # no value depends on it

POSITIONS = {  # d2, d9, d11
    1: (13.616, 3.996, 1.14993),
    2: (7.075, 5.835, 1.138663),
    3: (2.987, 7.674, 1.124575),
}


def rows(d2, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-71.2395, 1.0, 1.6968),  # 1
        (19.1004, d2, None),
        (15.5237, 1.6, 1.79952),
        (-27.6412, 0.2, None),
        (6.0233, 1.9912, 1.57309),  # 5
        (-25.2015, 3.0292, 1.80518),
        (4.1977, 4.7622, None),
        (13.9759, 2.7, 1.48749),
        (-9.5957, d9, None),
        (INF, 0.6, 1.51633),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5175649A/embodiment-6")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
