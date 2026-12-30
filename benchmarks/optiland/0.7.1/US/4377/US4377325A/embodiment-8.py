"""Zoom lens, 10 elements, 102.58 to 193 mm. Optiland 0.7.1.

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

POSITIONS = {  # d3, d8, d11, d17
    1: (5.936, 36.92, 14.577, 95.217742),
    2: (27.011, 15.846, 35.651, 94.982351),
    3: (42.146, 0.71, 50.786, 94.997657),
}


def rows(d3, d8, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (83.643, 6.74, 1.6516),  # 1
        (-212.523, 2.49, 1.64769),
        (191.847, d3, None),
        (-315.514, 1.58, 1.51633),
        (73.972, 5.23, None),  # 5
        (-50.788, 1.58, 1.691),
        (129.457, 4.88, 1.68893),
        (-84.647, d8, None),
        (154.659, 1.51, 1.78472),
        (45.712, 7.36, 1.717),  # 10
        (-90.848, d11, None),
        (54.9, 5.19, 1.6935),
        (136.19, 8.55, None),
        (-180.558, 3.11, 1.60717),
        (62.987, 8.8, None),  # 15
        (206.328, 5.15, 1.697),
        (-227.955, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4377325A/embodiment-8")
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
