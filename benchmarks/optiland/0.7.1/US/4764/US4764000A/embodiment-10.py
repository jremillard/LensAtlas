"""Camera lens, 10 elements, 100 mm, f/2.83. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d14, d20
    1: (INF, 6.0, 22.0, 37.443923),
    2: (258.9, 13.39, 14.62, 74.343391),
    3: (161.6, 27.66, 0.35, 99.271249),
}


def rows(d8, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (342.425, 3.7, 1.58913),  # 1
        (-151.492, 0.15, None),
        (36.925, 5.5, 1.6968),
        (170.158, 0.15, None),
        (28.844, 5.3, 1.72),  # 5
        (160.89, 0.35, None),
        (233.478, 2.5, 1.80741),
        (21.069, d8, None),
        (-194.459, 1.5, 1.7725),
        (62.842, 8.0, None),  # 10
        (-34.816, 3.5, 1.67339),
        (-23.916, 1.56, None),
        (-21.561, 3.0, 1.7725),
        (-26.074, d14, None),
        (-25.404, 2.5, 1.80741),  # 15
        (-39.307, 0.15, None),
        (-73.144, 3.5, 1.5168),
        (-31.941, 0.15, None),
        (65.787, 3.0, 1.5168),
        (607.223, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4764000A/embodiment-10")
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
