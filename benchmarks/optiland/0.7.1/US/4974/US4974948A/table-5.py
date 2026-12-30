"""Zoom lens, 7 elements, 45.17 to 46.48 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d11, d15
    1: (426.68, 3.26, -0.001832135),
    2: (295.93, 6.49, -0.002377722),
    3: (230.55, 9.72, -0.002683365),
}


def rows(d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (22.666, 3.5, 1.80922),  # 1
        (51.957, 0.1, None),
        (14.695, 4.0, 1.80401),
        (30.303, 1.8, 1.81265),
        (9.228, 11.87, None),  # 5
        (-9.817, 1.7, 1.81265),
        (-13.976, 0.2, None),
        (-29.496, 3.0, 1.65425),
        (-13.291, 0.1, None),
        (248.113, 2.59, 1.69979),  # 10
        (-248.113, d11, None),
        (-109.358, 2.5, 1.71615),
        (-63.411, 27.71, None),
        (INF, 0.7, 1.51825),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4974948A/table-5")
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
