"""Zoom lens, 14 elements, 36 to 133.4 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d22, d26
    1: (1.612, 25.569, 8.0, 41.722731),
    2: (18.432, 10.569, 3.8, 63.956754),
    3: (27.964, 2.069, 1.42, 71.801086),
}


def rows(d5, d12, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (192.581, 2.5, 1.80518),  # 1
        (71.822, 6.18, 1.58913),
        (-174.311, 0.1, None),
        (42.926, 3.86, 1.62299),
        (111.308, d5, None),  # 5
        (137.016, 1.4, 1.883),
        (16.787, 5.68, None),
        (-31.858, 1.53, 1.7859),
        (251.319, 0.1, None),
        (38.134, 7.06, 1.72825),  # 10
        (-14.903, 1.3, 1.834),
        (-71.956, d12, None),
        (INF, 1.0, None),
        (138.79, 3.37, 1.6968),
        (-114.582, 0.1, None),  # 15
        (53.085, 3.17, 1.6968),
        (150.399, 0.1, None),
        (27.121, 8.7, 1.6968),
        (-27.666, 6.09, 1.85026),
        (22.938, 3.48, None),  # 20
        (-587.464, 3.24, 1.72342),
        (-34.51, d22, None),
        (87.735, 3.55, 1.54072),
        (-23.498, 1.69, None),
        (-23.707, 1.4, 1.83481),  # 25
        (-449.648, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4629294A/example-5")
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
