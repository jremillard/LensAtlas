"""Macro lens, 8 elements, 51.5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d16
    1: (INF, 3.291, 0.99, 38.49998),
    2: (135.808, 7.016, 3.412, 59.33028),
    3: (81.6874, 6.016, 7.868, 75.5488),
}


def rows(d6, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (71.9126, 2.5631, 1.72916),  # 1
        (-171.0158, 0.135, None),
        (19.7855, 3.1449, 1.7725),
        (34.9886, 0.76, None),
        (93.2117, 1.2822, 1.58267),  # 5
        (16.3528, d6, None),
        (INF, 3.0, None),
        (-18.8909, 3.0858, 1.7552),
        (206.0456, 5.0491, 1.7725),
        (-23.1076, 0.165, None),  # 10
        (47.717, 3.2747, 1.7725),
        (-139.1554, d12, None),
        (-377.3011, 1.5, 1.51633),
        (31.4655, 1.6, None),
        (315.7777, 2.6094, 1.58267),  # 15
        (-73.0544, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4786153A/embodiment-1")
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
