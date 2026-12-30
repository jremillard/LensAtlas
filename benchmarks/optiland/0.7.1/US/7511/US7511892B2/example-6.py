"""Magnifying endoscope objective, 9 elements, up to 2.32 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.091  # no value depends on it

POSITIONS = {  # object distance, d9, d13, d15
    1: (20.0, 0.5, 3.602, 0.1),
    2: (2.0, 1.091, 2.384, 0.727),
    3: (0.25, 3.044, 0.184, 0.998),
}


def rows(d9, d13, d15):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 0.36, 1.88814),  # 1
        (1.1268, 0.73, None),
        (INF, 0.62, 1.51564),
        (INF, 1.379, None),
        (7.6809, 0.991, 1.48915),  # 5
        (-2.165, 0.02, None),
        (6.4186, 0.834, 1.64254),
        (-1.8148, 0.2, 2.01169),
        (-4.2665, d9, None),
        (INF, 0.03, None),  # 10
        (-24.8289, 0.2, 1.6052),
        (1.3187, 0.237, 1.69417),
        (2.3305, d13, None),
        (13.1694, 0.996, 1.48915),
        (-3.5702, d15, None),  # 15
        (3.4634, 1.058, 1.49846),
        (-20.8439, 0.42, 1.93429),
        (7.6387, 2.22, None),
        (INF, 0.4, 1.52498),
        (INF, 1.0, None),  # 20
        (INF, 0.6, 1.50801),
        (INF, 0.0, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7511892B2/example-6")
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
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
