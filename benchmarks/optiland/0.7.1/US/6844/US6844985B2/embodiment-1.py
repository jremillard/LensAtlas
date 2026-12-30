"""Endoscope objective with two focal lengths and four groups, 1.32 to 2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.066  # no value depends on it

POSITIONS = {  # object distance, d2, d4, d7, d12
    1: (10.0, 3.007, 0.651, 0.321, 0.05),
    2: (2.5, 0.978, 1.078, 1.922, 0.05),
}


def rows(d2, d4, d7, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (INF, 0.3, 1.883),  # 1
        (1.999, d2, None),
        (-221.978, 1.736, 1.87433),
        (-2.069, d4, None),
        (9.374, 0.312, 1.84666),  # 5
        (1.631, 1.1, 1.66792),
        (-3.552, d7, None),
        (-2.749, 0.3, 1.85026),
        (-5.986, 0.923, None),
        (INF, 1.0, 1.51633),  # 10
        (INF, 0.3, 1.53113),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6844985B2/embodiment-1")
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
