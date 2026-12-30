"""Telephoto lens, 7 elements, 105 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d11, d13
    1: (INF, 14.501, 3.043, 72.80111),
    2: (261.408, 29.796, 48.715, 72.798634),
}


def rows(d6, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (122.568, 6.08, 1.77279),  # 1
        (-2677.35, 0.19, None),
        (40.437, 10.118, 1.84042),
        (93.003, 1.9, None),
        (194.456, 2.85, 1.75692),  # 5
        (31.06, d6, None),
        (-35.65, 1.853, 1.71736),
        (INF, 9.738, 1.78797),
        (-43.01, 0.19, None),
        (1009.388, 7.79, 1.84042),  # 10
        (-105.762, d11, None),
        (244.557, 2.0, 1.4645),
        (137.036, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4392724A/embodiment-5")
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
