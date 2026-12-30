"""Endoscope objective, 7 elements, f/3.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.04  # no value depends on it

POSITIONS = {  # object distance, d7, d9
    1: (22.0, 0.32602, 2.77813),
    2: (3.3, 2.52093, 0.58323),
}


def rows(d7, d9):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (INF, 0.44, 1.88815),  # 1
        (1.4956, 0.6649, None),
        (INF, 0.715, 1.51965),
        (INF, 0.229, None),
        (-5.8091, 0.4486, 1.88815),  # 5
        (2.1545, 1.6075, 1.85504),
        (-9.0988, d7, None),
        (2.0446, 0.5475, 1.70442),
        (2.0342, d9, None),
        (INF, 0.1028, None),  # 10
        (4.7908, 1.5177, 1.59667),
        (-1.3254, 0.33, 1.97189),
        (-3.0836, 0.0722, None),
        (32.9197, 0.5799, 1.70442),
        (-3.4904, 0.6655, None),  # 15
        (INF, 3.9225, 1.73234),
        (INF, 0.88, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9766437B2/example-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
