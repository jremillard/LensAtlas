"""Zoom lens, 7 elements, 36 to 68.5 mm. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14
    1: (36.741, 45.997545),
    2: (0.55, 67.289586),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (42.3913, 2.09, 1.63854),  # 1
        (23.5091, 8.1, None),
        (442.1958, 1.99, 1.63854),
        (34.7672, 4.479, None),
        (32.291, 4.28, 1.68893),  # 5
        (73.6646, d6, None),
        (41.0666, 3.38, 1.6516),
        (-186.3587, 0.15, None),
        (24.5146, 3.59, 1.6583),
        (146.4997, 4.207, None),  # 10
        (-86.5398, 4.147, 1.80518),
        (20.7628, 5.332, None),
        (246.83, 3.443, 1.6398),
        (-30.4106, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4452512A/embodiment-1")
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
print(json.dumps(out))
