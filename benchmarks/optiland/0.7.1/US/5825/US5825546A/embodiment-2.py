"""Telephoto lens, 15 elements, 180 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d5, d8, d14, d25
    1: (INF, 6.0667, 4.8434, 40.3395, 65.998281),
    2: (432.1672, 12.8395, 16.1314, 29.0515, 65.998505),
    3: (245.0062, 6.0639, 33.4778, 11.7051, 65.999018),
}


def rows(d5, d8, d14, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (183.237, 2.25, 1.80384),  # 1
        (77.198, 6.2, 1.49782),
        (-185.599, 0.3, None),
        (63.926, 5.4, 1.49782),
        (414.66, d5, None),  # 5
        (70.897, 2.25, 1.79631),
        (35.866, 7.9, 1.60311),
        (428.039, d8, None),
        (194.013, 1.8, 1.6228),
        (28.238, 4.4, 1.80384),  # 10
        (56.085, 3.35, None),
        (-94.012, 3.6, 1.80518),
        (-52.47, 1.8, 1.62041),
        (45.324, d14, None),
        (-298.17, 1.8, 1.6727),  # 15
        (55.8, 4.95, 1.6172),
        (-48.381, 8.8, None),
        (110.751, 4.0, 1.6175),
        (-104.762, 1.1, None),
        (-98.59, 2.0, 1.6175),  # 20
        (170.315, 18.91, None),
        (-62.962, 2.25, 1.80454),
        (509.9, 1.1, None),
        (109.909, 4.1, 1.54814),
        (-91.101, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5825546A/embodiment-2")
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
