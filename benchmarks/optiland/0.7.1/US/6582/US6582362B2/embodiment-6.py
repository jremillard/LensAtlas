"""Endoscope objective, 5 elements, 1.07 to 1.16 mm, f/8.14 to 8.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.054  # no value depends on it

POSITIONS = {  # d7, d10, d11
    1: (0.6, 0.96, -0.0943989),
    2: (0.1, 1.46, 0.1235382),
}


def rows(d7, d10, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (INF, 0.5, 1.51633),  # 1
        (0.5, 0.45, None),
        (INF, 0.03, None),
        (INF, 0.6, 1.883),
        (-1.5, 0.4, None),  # 5
        (2.5, 0.6, 1.6968),
        (-8.0, d7, None),
        (7.8431, 0.7, 1.6968),
        (-3.346, 0.4, 1.78472),
        (-5.7819, d10, None),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6582362B2/embodiment-6")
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
