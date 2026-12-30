"""Zoom lens, 9 elements, 24.7 to 47 mm, f/4 to 7.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (12.4919, 5.6032),
    2: (6.8478, 19.4303),
    3: (3.3921, 35.5397),
}


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (48.662, 1.4, 1.5186),  # 1
        (9.559, 5.94, None),
        (100.989, 2.0, 1.56384),
        (1184.828, 0.45, None),
        (14.417, 3.0, 1.60717),  # 5
        (-63.718, 1.5, None),
        (-20.049, 3.3, 1.79631),
        (10.814, 4.58, 1.5186),
        (-18.051, 0.2, None),
        (46.58, 2.81, 1.5186),  # 10
        (-15.354, d11, None),
        (-139.781, 4.0, 1.67003),
        (-16.243, 0.5, None),
        (-18.624, 1.3, 1.7481),
        (174.141, 6.0, None),  # 15
        (-11.049, 1.2, 1.77279),
        (-20.995, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353163A/embodiment-8")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
