"""Symmetric copying lens with four lenses, F/5, f = 280 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 534.4462  # of the object

ROWS = [  # radius, thickness, index
    (88.7348, 15.232, 1.6935),  # 1
    (-269.724, 5.824, None),
    (-131.4096, 3.752, 1.58144),
    (117.096, 3.864, None),
    (INF, 3.864, None),  # 5
    (-117.096, 3.752, 1.58144),
    (131.4096, 5.824, None),
    (269.724, 15.232, 1.6935),
    (-88.7348, 534.4461, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4285579A/embodiment-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["lens_1"] = None  # this program cannot calculate it
out["lens_2"] = None  # this program cannot calculate it
print(json.dumps(out))
