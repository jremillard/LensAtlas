"""Zoom lens, 12 elements, 299.02 to 223.51 mm, f/16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d16, d22
    1: (560.505, 5.378, 5.378, 560.504269),
    2: (756.001, 9.078, 9.078, 357.807527),
    3: (850.864, 14.978, 14.978, 253.852292),
}


def rows(d6, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (40.57, 1.8, 1.49782),  # 1
        (28.77, 6.5, None),
        (242.776, 3.0, 1.62041),
        (73.363, 0.21, None),
        (36.698, 3.844, 1.64831),  # 5
        (48.271, d6, None),
        (45.776, 5.283, 1.58913),
        (2351.44, 1.917, 1.66755),
        (32.188, 1.598, None),
        (36.4, 4.218, 1.6935),  # 10
        (167.732, 25.323, None),
        (-167.732, 4.218, 1.6935),
        (-36.4, 1.598, None),
        (-32.188, 1.917, 1.66755),
        (-2351.44, 5.283, 1.58913),  # 15
        (-45.776, d16, None),
        (-48.271, 3.844, 1.64831),
        (-36.698, 0.21, None),
        (-73.363, 3.0, 1.62041),
        (-242.776, 6.5, None),  # 20
        (-28.77, 1.8, 1.49782),
        (-40.57, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4650295A/example-2")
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
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = abs(magnification(lens))
print(json.dumps(out))
