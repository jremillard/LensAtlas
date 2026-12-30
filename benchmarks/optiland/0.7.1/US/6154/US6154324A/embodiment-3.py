"""Macro lens, 9 elements, 123.03 to 108.05 mm, f/4 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d11, d17
    1: (INF, 1.5, 2.5, 76.022973),
    2: (172.83, 19.6, 39.3, 90.02796),
}


def rows(d10, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (63.621, 5.97, 1.7859),  # 1
        (153.735, 4.86, None),
        (32.213, 6.43, 1.618),
        (60.988, 2.1, 1.54072),
        (20.382, 17.18, None),  # 5
        (-1199.234, 3.6, 1.48749),
        (-45.774, 3.4, None),
        (-24.451, 3.72, 1.64769),
        (-510.512, 8.03, 1.734),
        (-28.532, d10, None),  # 10
        (INF, d11, None),
        (290.697, 2.1, 1.77541),
        (64.359, 2.12, None),
        (251.965, 2.3, 1.68809),
        (91.422, 15.54, None),  # 15
        (97.418, 5.0, 1.78913),
        (-418.865, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6154324A/embodiment-3")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
