"""Zoom lens, 16 elements, 32.5 to 107.9 mm, f/4.7 to 6.4. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d9, d17, d19, d30
    1: (415.591, 2.3, 17.749, 13.031, 50.23),
    2: (389.521, 27.75, 2.0, 3.45, 76.18),
}


def rows(d9, d17, d19, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (1320.564, 3.4, 1.59551),  # 1
        (68.727, 3.292, None),
        (74.591, 12.243, 1.618),
        (-192.688, 0.25, None),
        (74.502, 2.85, 1.80518),  # 5
        (49.504, 8.024, 1.48749),
        (158.671, 0.128, None),
        (42.831, 7.943, 1.618),
        (140.48, d9, None),
        (-684.017, 1.5, 1.7725),  # 10
        (16.28, 1.107, None),
        (34.531, 1.4, 1.7725),
        (18.492, 2.291, None),
        (-35.897, 1.3, 1.6968),
        (119.666, 0.1, None),  # 15
        (29.082, 2.5, 1.80518),
        (-150.836, d17, None),
        (39.987, 1.7, 1.6968),
        (95.778, d19, None),
        (15.953, 2.4, 1.6968),  # 20
        (36.985, 2.074, None),
        (-35.833, 1.3, 1.53172),
        (192.527, 3.339, None),
        (37.018, 1.5, 1.834),
        (14.096, 8.9, 1.48749),  # 25
        (-14.096, 1.958, None),
        (-12.279, 1.5, 1.83481),
        (-21.801, 0.1, None),
        (35.301, 3.0, 1.54072),
        (161.685, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4756608A/example-3")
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
print(json.dumps(out))
