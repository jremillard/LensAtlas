"""Zoom lens, 10 elements, 52.9 to 80.1 mm. Optiland 0.7.1.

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

POSITIONS = {  # d8, d16, d19
    1: (34.6194, 29.5067, 38.7),
    2: (20.15, 10.9499, 71.7),
    3: (4.9468, 10.0795, 87.8),
}


def rows(d8, d16, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (84.985, 10.2, 1.68893),  # 1
        (-363.927, 0.9, None),
        (-599.068, 1.9, 1.52944),
        (38.325, 8.5, None),
        (808.067, 1.9, 1.74443),  # 5
        (36.093, 7.5, None),
        (42.0, 4.9, 1.6223),
        (166.523, d8, None),
        (50.478, 2.85, 1.50032),
        (-104.125, 0.1, None),  # 10
        (23.244, 3.7, 1.50032),
        (117.891, 4.89, None),
        (-54.464, 1.9, 1.67163),
        (24.276, 6.0, None),
        (586.998, 6.1, 1.63854),  # 15
        (-28.238, d16, None),
        (-75.0, 1.5, 1.5168),
        (-217.0, 3.0, 1.6727),
        (-132.064, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4303311A/embodiment-1")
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
