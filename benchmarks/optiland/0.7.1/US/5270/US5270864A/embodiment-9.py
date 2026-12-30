"""Zoom copying lens, 5 elements, 189.7 to 199.7 mm, f/8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d2, d8, d10
    1: (390.059082, 1.0, 3.0, 374.74),
    2: (318.404827, 4.89, 7.1, 438.4042),
    3: (470.606043, 7.93, 9.67, 280.5939),
}


def rows(d2, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-177.5, 4.0, 1.5955),  # 1
        (-600.0, d2, None),
        (48.58, 10.0, 1.72),
        (149.55, 4.6, None),
        (-168.57, 3.8, 1.5927),  # 5
        (43.8, 6.2, None),
        (83.41, 8.5, 1.765),
        (-118.12, d8, None),
        (138.39, 3.7, 1.6129),
        (83.15, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270864A/embodiment-9")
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = abs(magnification(lens))
print(json.dumps(out))
