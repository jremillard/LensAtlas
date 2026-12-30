"""Zoom lens, 9 elements, 36 to 68 mm, f/3.71 to 5.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d18
    1: (28.09724, 9.80868, 44.302154),
    2: (12.76604, 14.10148, 55.340331),
    3: (2.28664, 10.32888, 69.591842),
}


def rows(d6, d11, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (42.9538, 1.7, 1.7481),  # 1
        (18.6729, 9.0, None),
        (-1257.1068, 1.2, 1.7481),
        (67.2504, 0.5, None),
        (27.7414, 3.6, 1.79504),  # 5
        (51.393, d6, None),
        (34.7935, 4.0, 1.6516),
        (-22.9172, 1.0, 1.60342),
        (313.8602, 1.0, None),
        (17.8387, 1.0, 1.75692),  # 10
        (15.378, d11, None),
        (INF, 0.0, None),
        (18.7094, 4.0, 1.7495),
        (45.8231, 1.5, None),
        (-368.2824, 6.0, 1.72825),  # 15
        (17.8973, 2.0, None),
        (39.4924, 4.5, 1.717),
        (-68.5074, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668668A/embodiment-9")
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
