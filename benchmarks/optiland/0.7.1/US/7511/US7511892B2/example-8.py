"""Magnifying endoscope objective, 8 elements, up to 2.55 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.052  # no value depends on it

POSITIONS = {  # object distance, d8, d10, d13
    1: (15.2, 1.519, 0.387, 0.514),
    2: (2.4, 0.325, 0.869, 1.226),
    3: (0.03, 0.163, 0.191, 2.066),
}


def rows(d8, d10, d13):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (INF, 0.3, 1.883),  # 1
        (1.0723, 1.276, None),
        (INF, 0.38, 1.52287),
        (INF, 0.591, None),
        (3.6296, 0.55, 1.72916),  # 5
        (-2.1059, 0.058, None),
        (-2.2092, 0.2, 1.69895),
        (1.8163, d8, None),
        (3.0143, 0.449, 1.7725),
        (-3.2808, d10, None),  # 10
        (2.1665, 0.35, 1.883),
        (8.4246, 0.06, None),
        (INF, d13, None),
        (-1.3735, 0.18, 1.84666),
        (4.4844, 0.495, None),  # 15
        (1.7886, 0.193, 1.92286),
        (1.1613, 0.328, None),
        (1.849, 0.88, 1.883),
        (INF, 0.683, None),
        (INF, 0.4, 1.514),  # 20
        (INF, 0.2, None),
        (INF, 0.6, 1.51633),
        (INF, 0.0, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7511892B2/example-8")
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
