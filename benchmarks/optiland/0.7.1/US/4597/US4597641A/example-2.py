"""Copying zoom lens, -1.41 to -0.64 times, 207 mm, F/6.7, 7 lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d14
    1: (330.58, 11.85, 432.82),
    2: (398.084, 5.0, 372.178),
    3: (493.548, 16.7, 265.021),
}


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (46.168, 4.23, 1.60548),  # 1
        (133.789, 2.16, None),
        (-666.586, 2.5, 1.54345),
        (44.7, 10.42, None),
        (69.752, 5.72, 1.70346),  # 5
        (-118.653, 7.22, None),
        (-55.07, 2.25, 1.62409),
        (105.47, 7.19, None),
        (-538.83, 7.41, 1.66152),
        (-52.737, d10, None),  # 10
        (-95.041, 6.96, 1.61686),
        (-44.695, 4.06, None),
        (-43.275, 4.0, 1.70557),
        (-130.527, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4597641A/example-2")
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
