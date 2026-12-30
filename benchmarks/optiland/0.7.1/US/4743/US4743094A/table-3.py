"""Relay lens 10.7x corrected for five wavelengths, printed from the object. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.5  # no value depends on it

ROWS = [  # radius, thickness, index
    (6.72, 0.684, 1.65426),  # 1
    (5.468, 2.014, None),
    (4.522, 0.855, 1.435),
    (-11.377, 0.212, None),
    (19.364, 0.684, 1.65426),  # 5
    (3.054, 0.252, None),
    (3.467, 0.855, 1.435),
    (-12.162, 112.6063, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4743094A/table-3")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["magnification"] = None  # this program cannot calculate it
print(json.dumps(out))
