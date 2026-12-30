"""Zoom lens, 14 elements, 11.726 to 66.926 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.59  # no value depends on it

POSITIONS = {  # d5, d10, d12, d24
    1: (2.785, 36.733, 3.419, 14.38593),
    2: (23.156, 13.171, 6.61, 14.38625),
    3: (35.787, 3.733, 3.418, 14.38402),
}


def rows(d5, d10, d12, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (145.12, 1.0, 1.5914),  # 1
        (38.616, 14.0, 1.4911),
        (-95.884, 0.1, None),
        (37.672, 4.5, 1.5186),
        (94.187, d5, None),  # 5
        (-86.661, 1.0, 1.4911),
        (14.605, 4.5, None),
        (-33.05, 1.2, 1.4911),
        (12.471, 2.8, 1.5914),
        (61.485, d10, None),  # 10
        (-15.79, 1.0, 1.4911),
        (-55.764, d12, None),
        (-61.301, 2.84, 1.4911),
        (-23.745, 0.1, None),
        (229.535, 7.77, 1.5014),  # 15
        (-14.609, 1.0, 1.5914),
        (-35.567, 0.09, None),
        (31.96, 4.74, 1.4911),
        (-151.061, 27.274, None),
        (38.343, 1.0, 1.5914),  # 20
        (10.013, 6.06, 1.4911),
        (-124.764, 0.09, None),
        (11.817, 2.0, 1.4911),
        (15.829, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4653872A/embodiment-4")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
