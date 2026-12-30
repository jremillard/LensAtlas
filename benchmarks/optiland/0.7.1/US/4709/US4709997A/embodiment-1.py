"""Zoom lens, 11 elements, 98.4 to 235.7 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d12, d19
    1: (667.904536, 2.99, 61.97, 174.699427),
    2: (647.021721, 22.99, 41.97, 196.650813),
    3: (623.701881, 39.99, 24.97, 218.384505),
    4: (609.355043, 58.49, 6.47, 233.577345),
}


def rows(d5, d12, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (142.19, 2.63, 1.71736),  # 1
        (82.533, 12.74, 1.49782),
        (-483.867, 0.1, None),
        (76.769, 7.0, 1.49782),
        (203.09, d5, None),  # 5
        (619.932, 1.42, 1.59319),
        (25.832, 7.08, None),
        (-311.324, 3.62, 1.71736),
        (-86.3, 1.62, 1.59319),
        (50.842, 1.41, None),  # 10
        (37.18, 4.32, 1.717),
        (144.368, d12, None),
        (41.012, 6.41, 1.49782),
        (178.844, 7.78, None),
        (420.448, 5.43, 1.51454),  # 15
        (53.028, 7.61, None),
        (112.927, 8.16, 1.5168),
        (-22.84, 1.53, 1.66755),
        (-52.642, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4709997A/embodiment-1")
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = abs(magnification(lens))
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table)
out["f_4"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_4"] = abs(magnification(lens))
print(json.dumps(out))
