"""Copying zoom lens, -1.41 to -0.64 times, 208 mm, F/6.7, 7 lenses. Optiland 0.7.1.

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
    1: (330.623, 10.29, 431.982),
    2: (398.003, 2.0, 372.895),
    3: (494.014, 16.18, 262.722),
}


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (47.915, 5.5, 1.64254),  # 1
        (137.919, 3.02, None),
        (-767.423, 2.5, 1.59911),
        (47.434, 11.53, None),
        (73.483, 5.57, 1.80401),  # 5
        (-128.317, 7.07, None),
        (-60.754, 2.25, 1.65407),
        (98.491, 8.56, None),
        (-443.401, 6.5, 1.64254),
        (-55.939, d10, None),  # 10
        (-99.604, 6.7, 1.59911),
        (-44.025, 3.17, None),
        (-43.207, 4.0, 1.70557),
        (-125.083, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4597641A/example-3")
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
