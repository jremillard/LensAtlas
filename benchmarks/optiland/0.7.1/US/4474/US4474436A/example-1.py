"""Zoom lens, 8 elements, 32.1 to 50.2 mm, f/4.8 to 4.5. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d6, d16
    1: (305.539, 50.33, 38.901068),
    2: (341.51, 3.0, 50.260433),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-1322.943, 4.5, 1.72916),  # 1
        (-140.878, 5.51, None),
        (1475.589, 2.0, 1.834),
        (29.209, 5.8, None),
        (33.591, 4.5, 1.80518),  # 5
        (66.896, d6, None),
        (25.748, 2.7, 1.8061),
        (84.754, 0.1, None),
        (16.542, 2.7, 1.7725),
        (49.702, 1.68, None),  # 10
        (386.228, 1.33, 1.80518),
        (13.52, 4.68, None),
        (-79.226, 3.83, 1.7725),
        (-34.093, 0.2, None),
        (-372.101, 2.5, 1.8061),  # 15
        (-76.432, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4474436A/example-1")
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
