"""Camera lens, 8 elements, 51.6 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d14, d16
    1: (INF, 6.05, 0.88, 4.15, 39.052681),
    2: (79.498175, 8.36, 23.97, 27.25, 39.249964),
}


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (253.43, 2.2, 1.72),  # 1
        (-82.08, 0.15, None),
        (22.17, 2.85, 1.7859),
        (59.58, 0.99, None),
        (-612.18, 1.46, 1.60342),  # 5
        (18.19, d6, None),
        (INF, 3.0, None),
        (-15.32, 2.52, 1.68893),
        (-139.61, 3.5, 1.713),
        (-19.62, 0.15, None),  # 10
        (352.18, 2.98, 1.7725),
        (-39.98, d12, None),
        (45.82, 1.6, 1.60311),
        (32.95, d14, None),
        (444.57, 1.8, 1.48749),  # 15
        (-607.46, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4807983A/example-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
