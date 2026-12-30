"""Macro lens, 8 elements, 100 mm, f/2.8. Optiland 0.7.1.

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
    1: (INF, 0.382, 84.600417),
    2: (120.772506, 25.172, 151.624916),
}


def rows(d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (142.161, 5.318, 1.6935),  # 1
        (209.665, 0.195, None),
        (82.605, 8.748, 1.49782),
        (40.054, 18.018, None),
        (60.953, 10.802, 1.834),  # 5
        (-251.515, 7.383, None),
        (-74.114, 2.851, 1.60342),
        (54.396, 8.834, None),
        (121.748, 1.95, 1.80518),
        (44.674, 11.932, 1.7725),  # 10
        (-65.028, d11, None),
        (-238.986, 1.95, 1.834),
        (74.138, 16.631, None),
        (165.046, 10.861, 1.717),
        (-88.018, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4772108A/example-3")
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
