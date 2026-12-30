"""Macro lens, 8 elements, 51.5 mm, f/2.86. Optiland 0.7.1.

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
    1: (INF, 3.6, 0.727, 38.49909),
    2: (135.854, 7.289, 2.336, 60.97513),
    3: (81.6126, 6.69, 6.107, 78.91646),
}


def rows(d6, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (61.2176, 2.5, 1.72),  # 1
        (-213.6049, 0.15, None),
        (18.286, 3.0, 1.7859),
        (29.1936, 0.72, None),
        (60.8301, 1.24, 1.58144),  # 5
        (14.7356, d6, None),
        (INF, 3.3, None),
        (-18.2868, 2.74, 1.7618),
        (278.6021, 5.3, 1.7725),
        (-22.8068, 0.15, None),  # 10
        (43.1647, 2.9111, 1.72),
        (-122.2355, d12, None),
        (-5146.8708, 1.4, 1.51633),
        (30.3529, 2.08, None),
        (-398.4014, 2.41, 1.58144),  # 15
        (-53.695, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4786153A/embodiment-4")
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
