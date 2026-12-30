"""Telephoto lens, 16 elements, 180 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d5, d8, d14, d27
    1: (INF, 6.4345, 4.7626, 43.3604, 53.559347),
    2: (431.933, 13.576, 16.6651, 31.4579, 53.560916),
    3: (244.0751, 6.4315, 34.9099, 13.2131, 53.562296),
}


def rows(d5, d8, d14, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (210.652, 2.3, 1.80454),  # 1
        (80.0, 6.4, 1.49782),
        (-170.682, 0.3, None),
        (64.787, 5.5, 1.49782),
        (397.531, d5, None),  # 5
        (72.793, 2.3, 1.79631),
        (36.623, 8.1, 1.603),
        (529.679, d8, None),
        (168.0, 1.8, 1.6228),
        (28.834, 4.6, 1.80384),  # 10
        (56.808, 3.45, None),
        (-96.0, 3.7, 1.80518),
        (-55.097, 1.8, 1.62041),
        (45.762, d14, None),
        (730.0, 1.8, 1.73038),  # 15
        (80.0, 5.5, 1.62041),
        (-53.426, 1.4, None),
        (-111.123, 3.0, 1.62041),
        (-101.482, 26.7, None),
        (-66.0, 2.3, 1.7481),  # 20
        (-297.14, 2.3, None),
        (60.554, 2.5, 1.54739),
        (52.5, 5.8, None),
        (59.507, 6.0, 1.54814),
        (-115.4, 1.5, None),  # 25
        (-94.139, 2.0, 1.54739),
        (262.2, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5825546A/embodiment-6")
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
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
