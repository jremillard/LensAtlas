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
    1: (36.249, 43.995843),
    2: (1.792, 65.404986),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (40.7425, 2.04, 1.63854),  # 1
        (21.204, 8.035, None),
        (-420.9044, 1.94, 1.63854),
        (46.1762, 3.921, None),
        (34.6606, 4.17, 1.72342),  # 5
        (84.0243, d6, None),
        (47.5549, 6.345, 1.6583),
        (-86.9323, 1.38, None),
        (24.9887, 3.521, 1.6583),
        (97.9338, 3.835, None),  # 10
        (-77.1075, 6.447, 1.80518),
        (23.2424, 3.108, None),
        (-693.5659, 2.845, 1.64769),
        (-28.6171, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4452512A/embodiment-3")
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
