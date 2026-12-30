"""Magnifying endoscope objective, 13 elements, up to 2.99 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.066  # no value depends on it

POSITIONS = {  # object distance, d13, d16, d18
    1: (15.55, 0.28, 0.05, 3.25),
    2: (1.76, 0.56, 0.42, 2.6),
    3: (0.02, 2.62, 0.56, 0.4),
}


def rows(d13, d16, d18):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (INF, 0.28, 1.88814),  # 1
        (1.1135, 0.568, None),
        (INF, 0.482, 1.51564),
        (INF, 0.164, None),
        (-11.5354, 1.199, 1.48915),  # 5
        (-1.5937, 0.017, None),
        (-3.2477, 0.735, 1.48915),
        (-1.1248, 0.446, 1.85504),
        (-1.7087, 0.016, None),
        (17.6407, 0.807, 1.48915),  # 10
        (-1.2021, 0.2, 2.01169),
        (-1.7365, 0.16, None),
        (INF, d13, None),
        (-1.299, 0.16, 1.6052),
        (391.5031, 0.589, 1.70442),  # 15
        (-1.5298, d16, None),
        (-4.2334, 0.2, 1.56606),
        (2.0245, d18, None),
        (13.6209, 1.0, 1.49846),
        (-3.4492, 0.047, None),  # 20
        (3.7872, 0.612, 1.48915),
        (12.6718, 0.096, None),
        (2.6412, 1.325, 1.48915),
        (-9.4908, 0.144, None),
        (-6.8639, 0.327, 1.93429),  # 25
        (3.2569, 0.886, None),
        (INF, 0.311, 1.52498),
        (INF, 0.789, None),
        (INF, 1.166, 1.51825),
        (INF, 0.0, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7511892B2/example-3")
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
