"""Zoom lens, 13 elements, 70.0001 to 90.0011 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d24
    1: (4.096, 40.3052),
    2: (3.5168, 48.9369),
    3: (3.0662, 57.5709),
}


def rows(d14, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (49.763, 1.5, 1.79668),  # 1
        (12.223, 2.8, None),
        (17.804, 4.8, 1.65128),
        (-117.96, 2.5, None),
        (-20.603, 4.2, 1.79631),  # 5
        (-26.173, 1.3, None),
        (52.645, 1.0, 1.79631),
        (9.276, 5.2, 1.58267),
        (-69.394, 1.2, None),
        (51.684, 4.6, 1.48749),  # 10
        (-10.366, 2.0, 1.80518),
        (-13.798, 2.01, None),
        (-35.887, 1.2, 1.5186),
        (-25.338, d14, None),
        (-40.025, 2.5, 1.79631),  # 15
        (-15.07, 1.8, None),
        (-12.815, 1.1, 1.713),
        (-138.923, 3.2, None),
        (-13.816, 2.1, 1.713),
        (-49.714, 1.0, None),  # 20
        (25.211, 2.0, 1.59507),
        (-73.798, 0.2, None),
        (-128.098, 1.0, 1.86994),
        (28.052, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5082360A/embodiment-5-with-converter")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
