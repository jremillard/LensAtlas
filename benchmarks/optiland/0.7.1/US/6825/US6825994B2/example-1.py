"""Telephoto lens, 14 elements, 180 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12, d17, d18, d23, d28
    1: (INF, 2.69, 19.4, 18.77, 28.9, 67.722316),
    2: (244.836, 20.59, 1.5, 1.5, 46.17, 67.692432),
    3: (246.301, 20.59, 1.5, 1.5, 42.78, 67.722312),
}


def rows(d12, d17, d18, d23, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (304.816, 4.29, 1.48749),  # 1
        (-185.124, 0.2, None),
        (126.044, 7.44, 1.497),
        (-89.603, 2.15, None),
        (-80.808, 2.7, 1.801),  # 5
        (-506.338, 0.2, None),
        (80.402, 4.63, 1.497),
        (359.596, 5.83, None),
        (51.039, 2.9, 1.80518),
        (40.198, 1.36, None),  # 10
        (52.901, 6.13, 1.48749),
        (-180.408, d12, None),
        (-242.79, 1.8, 1.883),
        (38.024, 5.57, None),
        (-64.352, 1.6, 1.48749),  # 15
        (42.112, 5.08, 1.84666),
        (-1388.605, d17, None),
        (INF, d18, None),
        (35.581, 6.5, 1.762),
        (INF, 0.15, None),  # 20
        (87.733, 6.5, 1.497),
        (-47.307, 2.0, 1.5927),
        (23.569, d23, None),
        (INF, 11.36, None),
        (-30.318, 3.0, 1.834),  # 25
        (-42.248, 0.15, None),
        (112.95, 6.5, 1.48749),
        (-62.27, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6825994B2/example-1")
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
