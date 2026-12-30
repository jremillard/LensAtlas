"""Zoom copying lens, 5 elements, 177.8 to 201 mm, f/8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d2, d6, d8, d10
    1: (504.405894, 21.12, 4.46, 10.87, 242.0847),
    2: (456.589046, 8.49, 4.71, 3.41, 309.6874),
    3: (390.808774, 4.0, 4.8, 0.8, 382.4777),
    4: (318.144413, 7.86, 4.72, 3.45, 448.712),
    5: (239.377123, 20.05, 4.49, 11.82, 507.0479),
}


def rows(d2, d6, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-212.0, 4.0, 1.67),  # 1
        (INF, d2, None),
        (46.33, 5.7, 1.7495),
        (153.89, 8.1, None),
        (-148.46, 3.2, 1.6259),  # 5
        (41.45, d6, None),
        (71.82, 4.5, 1.7883),
        (-118.27, d8, None),
        (115.0, 3.5, 1.671),
        (73.7, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270864A/embodiment-2")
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
out["m_1"] = abs(magnification(lens))
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = abs(magnification(lens))
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table)
out["f_5"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_5"] = abs(magnification(lens))
print(json.dumps(out))
