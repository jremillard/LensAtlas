"""Zoom lens, 12 elements, 9.75 to 28 mm, f/0.97 to 1.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d11, d22
    1: (29.565, 1.9, 1.010063),
    2: (14.978, 9.975, 1.009911),
    3: (2.4, 29.969, 1.009962),
}


def rows(d5, d11, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (202.38, 1.2, 1.7725),  # 1
        (65.702, 1.5, None),
        (-78.718, 1.2, 1.7725),
        (19.681, 2.9, 1.84666),
        (54.748, d5, None),  # 5
        (108.147, 1.2, 1.84666),
        (37.029, 4.0, 1.7725),
        (-48.325, 0.1, None),
        (37.917, 3.9, 1.7725),
        (-44.297, 1.2, 1.84666),  # 10
        (INF, d11, None),
        (INF, 1.5, None),
        (10.928, 5.0, 1.7725),
        (11.596, 2.9, None),
        (-29.259, 1.6, 1.7569),  # 15
        (10.561, 2.1, None),
        (-174.001, 2.2, 1.7725),
        (-15.827, 0.1, None),
        (14.911, 3.35, 1.7725),
        (-32.146, 2.72, None),  # 20
        (INF, 4.9, 1.53996),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-23")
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
