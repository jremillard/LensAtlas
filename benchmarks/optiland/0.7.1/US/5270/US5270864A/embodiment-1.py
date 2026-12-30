"""Zoom copying lens, 5 elements, 176.1 to 198.9 mm, f/8. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d2, d6, d8, d10
    1: (502.62188, 18.82, 6.6, 10.73, 238.6094),
    2: (455.866062, 5.61, 6.86, 4.26, 304.7765),
    3: (391.248577, 1.0, 6.95, 2.0, 376.174),
    4: (318.397364, 5.28, 6.87, 4.1, 442.7252),
    5: (238.553695, 18.82, 6.6, 10.73, 502.6776),
}


def rows(d2, d6, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-187.45, 3.0, 1.67),  # 1
        (-1000.0, d2, None),
        (41.37, 7.5, 1.717),
        (147.76, 3.1, None),
        (-206.15, 3.4, 1.6129),  # 5
        (37.85, d6, None),
        (76.03, 6.4, 1.7725),
        (-123.77, d8, None),
        (107.6, 4.0, 1.67),
        (66.49, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270864A/embodiment-1")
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
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table)
out["f_5"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_5"] = abs(magnification(lens))
print(json.dumps(out))
