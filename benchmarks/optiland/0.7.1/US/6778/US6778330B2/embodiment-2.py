"""Telephoto lens, 4 elements, 36.852 to 37.651 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d3, d7, d11
    1: (INF, 12.118, 13.091, 0.5),
    2: (1892.1, 12.118, 13.834, 0.4999982),
    3: (1919.1, 14.195, 13.091, 0.4999932),
    4: (1879.7, 10.976, 14.233, 0.5000029),
}


def rows(d3, d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (21.595, 2.5, 1.51633),  # 1
        (-25.986, 1.2, 1.62004),
        (147.545, d3, None),
        (11.467, 1.5, 1.51633),
        (30.126, 2.0, None),  # 5
        (9.019, 1.2, 1.62004),
        (6.5, d7, None),
        (INF, 2.35, 1.51633),
        (INF, 5.2, None),
        (INF, 1.0, 1.51633),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6778330B2/embodiment-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
print(json.dumps(out))
