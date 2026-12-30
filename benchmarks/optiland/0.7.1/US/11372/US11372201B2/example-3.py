"""Telephoto lens, 11 elements, 582 mm, f/11.31. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d10
    1: (INF, 73.9, 2.1),
    2: (4171.5, 55.33, 20.67),
}


def rows(d8, d10):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (133.448, 4.39, 1.59349),  # 1
        (245.324, 9.88, None),
        (54.814, 10.0, 1.43875),
        (-294.426, 8.61, None),
        (59.825, 5.12, 1.43875),  # 5
        (631.348, 1.04, None),
        (-254.244, 1.3, 1.741),
        (50.472, d8, None),
        (64.215, 1.81, 1.497),
        (103.624, d10, None),  # 10
        (INF, 5.0, None),
        (-63.723, 1.0, 1.91082),
        (87.812, 3.0, 1.738),
        (-56.968, 11.15, None),
        (115.364, 3.17, 1.738),  # 15
        (-37.33, 2.45, 1.497),
        (180.804, 0.79, None),
        (-66.872, 1.38, 1.91082),
        (79.176, 2.11, None),
        (-814.769, 1.89, 1.48749),  # 20
        (-67.269, 178.41, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11372201B2/example-3")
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
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
