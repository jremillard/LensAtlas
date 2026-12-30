"""Telephoto lens, 9 elements, 100 mm, f/3.6. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d13, d17
    1: (INF, 2.16, 33.634424),
    2: (1107.74231, 10.81, 33.640478),
}


def rows(d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (38.086, 3.92, 1.48749),  # 1
        (722.344, 0.17, None),
        (44.341, 3.98, 1.497),
        (-184.266, 0.91, None),
        (-169.021, 1.65, 1.6727),  # 5
        (74.825, 0.17, None),
        (26.266, 2.67, 1.48749),
        (56.149, 10.17, None),
        (200.934, 1.73, 1.80518),
        (-93.087, 0.97, 1.6125),  # 10
        (16.424, 18.28, None),
        (34.3, 1.59, 1.48749),
        (104.99, d13, None),
        (-180.05, 1.65, 1.63636),
        (-35.61, 0.91, None),  # 15
        (-33.61, 0.97, 1.6779),
        (-213.17, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4709998A/embodiment-3")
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
