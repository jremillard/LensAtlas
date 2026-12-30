"""Camera lens, 14 elements, 59.83 mm, f/4.08. Optiland 0.7.1.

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
    1: (INF, 1.7),
    2: (603.2, 7.512),
    3: (125.0, 30.764),
}


def rows(d10):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (-427.297, 1.419, 1.83481),  # 1
        (29.73, 12.098, None),
        (49.823, 3.829, 1.834),
        (-76.827, 19.998, None),
        (INF, 9.0, None),  # 5
        (-25.84, 1.29, 1.84666),
        (63.853, 11.0, 1.48749),
        (-29.534, 0.2, None),
        (378.417, 3.492, 1.90366),
        (-50.4, d10, None),  # 10
        (28.217, 4.053, 1.90366),
        (-895.027, 0.9, 1.78472),
        (25.475, 5.3, None),
        (84.906, 1.0, 1.883),
        (21.867, 7.5, 1.62004),  # 15
        (-37.274, 1.0, 1.72342),
        (-80.621, 0.2, None),
        (56.873, 3.741, 1.69895),
        (-49.738, 1.2, 1.883),
        (57.058, 1.688, None),  # 20
        (-104.803, 1.2, 1.90366),
        (104.803, 0.302, None),
        (46.876, 3.215, 1.497),
        (288.8, 47.811, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7880797B2/embodiment-3")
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
