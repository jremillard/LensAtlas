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
    1: (INF, 3.291, 0.99, 38.52137),
    2: (134.806, 7.152, 4.715, 56.87992),
    3: (81.6324, 7.127, 8.399, 74.5372),
}


def rows(d6, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (148.9792, 2.5631, 1.72916),  # 1
        (-100.8477, 0.135, None),
        (19.6669, 3.1449, 1.7725),
        (46.5278, 1.0165, None),
        (370.0493, 1.2822, 1.58267),  # 5
        (16.1179, d6, None),
        (INF, 3.0, None),
        (-17.9561, 2.0, 1.7552),
        (-359.33, 4.0, 1.7725),
        (-21.1552, 0.165, None),  # 10
        (58.776, 3.2747, 1.7725),
        (-74.8374, d12, None),
        (-303.7594, 1.5, 1.51633),
        (34.8188, 1.8245, None),
        (-379.9382, 2.5841, 1.56732),  # 15
        (-57.1724, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4786153A/embodiment-3")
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
