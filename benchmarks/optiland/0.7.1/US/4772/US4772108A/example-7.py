"""Macro lens, 8 elements, 100 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d9, d15
    1: (INF, 3.709, 72.147403),
    2: (125.035684, 33.42, 118.616603),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (76.392, 4.114, 1.51118),  # 1
        (39.413, 13.513, None),
        (60.604, 8.038, 1.834),
        (-207.927, 7.486, None),
        (-100.197, 9.347, 1.57501),  # 5
        (44.565, 5.34, None),
        (84.743, 2.925, 1.72825),
        (32.332, 24.146, 1.72916),
        (-63.818, d9, None),
        (-636.676, 2.925, 1.762),  # 10
        (62.718, 3.585, None),
        (-449.029, 2.925, 1.6727),
        (898.57, 15.56, None),
        (155.152, 8.015, 1.804),
        (-120.273, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4772108A/example-7")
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
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
