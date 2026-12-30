"""Zoom lens, 7 elements, 38.7 to 103.1 mm, f/4.5 to 9. Optiland 0.7.1.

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

POSITIONS = {  # d8, d14
    1: (15.01, 7.010189),
    2: (8.08, 28.728692),
    3: (3.8, 64.451752),
}


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (19.872, 2.53, 1.51602),  # 1
        (70.448, 1.39, None),
        (-23.895, 8.75, 1.816),
        (13.302, 0.1, None),
        (13.731, 5.2, 1.63854),  # 5
        (-29.312, 0.1, None),
        (27.115, 3.6, 1.456),
        (-22.673, d8, None),
        (-42.373, 2.82, 1.58921),
        (-17.028, 2.38, None),  # 10
        (-17.518, 1.5, 1.755),
        (-148.066, 3.98, None),
        (-13.065, 1.5, 1.456),
        (-42.368, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5398135A/embodiment-1")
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
