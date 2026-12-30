"""Zoom lens, 6 elements, 39.5 to 40.55 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d9, d13
    1: (376.85, 0.83, -0.008472956),
    2: (262.27, 3.6, -0.001317525),
    3: (204.98, 6.38, -0.001907326),
}


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (21.12, 3.3, 1.80401),  # 1
        (47.768, 0.1, None),
        (12.298, 4.0, 1.79013),
        (27.536, 1.1, 1.79192),
        (8.301, 10.35, None),  # 5
        (-9.781, 1.7, 1.81265),
        (-14.596, 0.2, None),
        (-51.466, 3.16, 1.7762),
        (-15.429, d9, None),
        (-104.497, 2.5, 1.60548),  # 10
        (-55.749, 24.38, None),
        (INF, 0.7, 1.51825),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4974948A/table-9")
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
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = abs(magnification(lens))
print(json.dumps(out))
