"""Camera lens, 13 elements, 60.05 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10
    1: (INF, 1.738),
    2: (605.5, 7.448),
    3: (125.5, 30.292),
}


def rows(d10):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-487.139, 1.419, 1.83481),  # 1
        (29.473, 12.83, None),
        (53.775, 3.8, 1.834),
        (-73.478, 20.04, None),
        (INF, 9.0, None),  # 5
        (-28.607, 1.29, 1.84666),
        (64.741, 11.0, 1.48749),
        (-30.535, 0.2, None),
        (410.431, 3.357, 1.90366),
        (-53.519, d10, None),  # 10
        (27.456, 4.073, 1.90366),
        (INF, 0.9, 1.78472),
        (25.0, 5.3, None),
        (85.165, 1.2, 1.883),
        (21.152, 7.5, 1.62004),  # 15
        (-98.126, 1.839, None),
        (179.755, 3.537, 1.71736),
        (-35.462, 1.2, 1.883),
        (165.604, 1.144, None),
        (-113.231, 1.2, 1.90366),  # 20
        (113.231, 0.324, None),
        (47.726, 3.005, 1.497),
        (156.071, 48.156, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7880797B2/embodiment-2")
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
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
