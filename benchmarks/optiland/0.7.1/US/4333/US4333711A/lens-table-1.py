"""Reproduction lens, 8 elements, 247.2 to 255 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d14
    1: (504.108864, 38.06, 373.517466),
    2: (455.704858, 5.0, 455.007437),
}


def rows(d4, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (98.943, 5.0, 1.51633),  # 1
        (54.662, 6.09, None),
        (54.954, 9.99, 1.51112),
        (81.487, d4, None),
        (53.339, 9.01, 1.6935),  # 5
        (167.595, 12.42, 1.61293),
        (41.833, 7.1, None),
        (65.07, 4.5, 1.60311),
        (110.597, 19.91, None),
        (-149.268, 5.0, 1.60311),  # 10
        (-76.765, 5.74, None),
        (-43.201, 12.51, 1.57309),
        (-107.943, 9.07, 1.6779),
        (-60.832, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4333711A/lens-table-1")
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
