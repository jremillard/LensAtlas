"""Zoom lens, 8 elements, 24.7 to 47.001 mm, f/4 to 7.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (12.7074, 5.648134),
    2: (6.8392, 19.640948),
    3: (3.2462, 35.945188),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (20.276, 1.4, 1.5186),  # 1
        (8.605, 8.3, None),
        (17.141, 3.0, 1.60717),
        (-50.434, 1.5, None),
        (-18.928, 3.3, 1.79631),  # 5
        (12.348, 4.5, 1.5186),
        (-15.644, 0.2, None),
        (62.738, 2.8, 1.5186),
        (-15.275, d9, None),
        (-242.922, 3.0, 1.67003),  # 10
        (-17.147, 0.5, None),
        (-19.696, 1.3, 1.7481),
        (119.721, 6.0, None),
        (-11.661, 1.2, 1.6968),
        (-25.029, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353163A/embodiment-10")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
