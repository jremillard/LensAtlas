"""Zoom lens, 8 elements, 36 to 68 mm. Optiland 0.7.1.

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

POSITIONS = {  # d6, d15
    1: (27.29, 45.603707),
    2: (11.462, 55.016118),
    3: (0.689, 67.115978),
}


def rows(d6, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (36.381, 1.85, 1.72),  # 1
        (18.185, 8.15, None),
        (-118.308, 1.3, 1.72),
        (53.83, 0.45, None),
        (30.777, 3.95, 1.75692),  # 5
        (158.841, d6, None),
        (55.458, 2.65, 1.6228),
        (-96.637, 0.1, None),
        (20.948, 4.3, 1.6516),
        (-91.379, 1.15, 1.64831),  # 10
        (74.715, 3.3, None),
        (-68.527, 2.95, 1.72825),
        (20.167, 2.55, None),
        (156.718, 2.75, 1.64831),
        (-27.568, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4770509A/embodiment-3")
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
