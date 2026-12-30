"""Endoscope objective with two focal lengths and four groups, 1.426 to 1.988 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.071  # no value depends on it

POSITIONS = {  # object distance, d2, d4, d7, d12
    1: (10.0, 2.562, 0.3, 0.3, 0.05),
    2: (2.5, 0.981, 0.4, 1.771, 0.05),
}


def rows(d2, d4, d7, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (INF, 0.3, 1.883),  # 1
        (2.1, d2, None),
        (-71.482, 1.497, 1.804),
        (-1.661, d4, None),
        (INF, 1.2, 1.6968),  # 5
        (-1.227, 0.3, 1.84666),
        (-3.56, d7, None),
        (-2.527, 0.45, 1.84666),
        (-4.431, 1.026, None),
        (INF, 1.0, 1.51633),  # 10
        (INF, 0.3, 1.53113),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6844985B2/embodiment-4")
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
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
