"""Copying zoom lens, -1.41 to -0.64 times, 227 mm, F/6, 7 lenses. Optiland 0.7.1.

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
    1: (356.865, 13.92, 472.74),
    2: (430.536, 5.0, 407.992),
    3: (535.6, 20.28, 287.6),
}


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (54.668, 6.97, 1.62287),  # 1
        (142.646, 2.47, None),
        (-1271.968, 3.0, 1.54345),
        (48.599, 9.99, None),
        (69.878, 7.06, 1.67),  # 5
        (-127.66, 8.43, None),
        (-60.312, 2.5, 1.62409),
        (112.013, 8.83, None),
        (-806.748, 9.26, 1.65141),
        (-57.89, d10, None),  # 10
        (-87.535, 7.66, 1.61686),
        (-48.72, 4.76, None),
        (-47.979, 4.0, 1.70557),
        (-114.707, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4597641A/example-1")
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
