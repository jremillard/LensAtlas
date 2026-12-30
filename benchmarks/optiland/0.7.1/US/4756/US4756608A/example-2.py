"""Zoom lens, 15 elements, 36.13 to 117.8 mm, f/4.7 to 6.4. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d9, d15, d17, d28
    1: (406.901, 2.3, 21.349, 10.976, 55.9),
    2: (380.566, 28.63, 2.5, 3.5, 82.23),
}


def rows(d9, d15, d17, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (168.138, 3.5, 1.60342),  # 1
        (58.686, 3.989, None),
        (63.616, 12.0, 1.618),
        (-465.854, 0.1, None),
        (90.013, 2.85, 1.80518),  # 5
        (54.096, 8.0, 1.48749),
        (169.871, 0.2, None),
        (45.588, 7.9, 1.618),
        (198.737, d9, None),
        (2818.623, 1.5, 1.7725),  # 10
        (13.866, 3.373, None),
        (-43.348, 1.4, 1.7725),
        (43.348, 0.411, None),
        (25.982, 2.7, 1.80518),
        (-220.685, d15, None),  # 15
        (44.514, 1.7, 1.6968),
        (101.824, d17, None),
        (16.552, 2.4, 1.6968),
        (28.403, 3.22, None),
        (-22.1, 1.4, 1.53172),  # 20
        (-43.52, 2.528, None),
        (48.045, 1.5, 1.834),
        (16.043, 8.5, 1.48749),
        (-16.043, 3.603, None),
        (-13.443, 1.5, 1.8061),  # 25
        (-22.439, 0.1, None),
        (39.713, 3.2, 1.54814),
        (309.057, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4756608A/example-2")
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
lens = build(table, distance=distance)
out["m_1"] = abs(magnification(lens))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
