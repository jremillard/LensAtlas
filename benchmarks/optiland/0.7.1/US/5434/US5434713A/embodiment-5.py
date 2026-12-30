"""Fisheye lens, 8 elements, 15.4 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.77  # no value depends on it

POSITIONS = {  # object distance, d14, d17
    1: (INF, 0.05, 37.999449),
    2: (453.6264, 0.3253, 38.510656),
}


def rows(d14, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (66.028, 1.96, 1.67025),  # 1
        (12.061, 8.0, None),
        (59.825, 2.95, 1.73038),
        (300.32, 0.98, None),
        (223.777, 1.96, 1.64),  # 5
        (17.224, 4.9, None),
        (62.981, 9.8, 1.72825),
        (-171.273, 2.94, None),
        (INF, 1.8, 1.5168),
        (INF, 0.78, None),  # 10
        (20.191, 3.9, 1.4645),
        (21.788, 1.65, None),
        (-76.172, 2.8, 1.4645),
        (-17.891, d14, None),
        (42.043, 7.36, 1.48749),  # 15
        (-13.281, 1.0, 1.86074),
        (-21.946, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5434713A/embodiment-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
