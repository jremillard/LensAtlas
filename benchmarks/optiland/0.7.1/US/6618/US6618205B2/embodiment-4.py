"""Endoscope objective with two focal lengths for a close look, 1.3 to 1.89 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.065  # no value depends on it

POSITIONS = {  # object distance, d4, d10, d13
    1: (10.0, 1.02, 1.16, 0.05),
    2: (2.5, 0.4, 3.23, 0.05),
}


def rows(d4, d10, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (INF, 0.3, 1.883),  # 1
        (1.138, 0.38, None),
        (2.586, 0.54, 1.84666),
        (2.632, d4, None),
        (INF, 0.06, None),  # 5
        (7.835, 1.13, 1.883),
        (-1.92, 1.03, None),
        (15.798, 0.3, 1.84666),
        (1.466, 1.24, 1.58913),
        (-2.543, d10, None),  # 10
        (INF, 1.0, 1.51633),
        (INF, 0.3, 1.53113),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6618205B2/embodiment-4")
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
