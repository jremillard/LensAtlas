"""Optical pickup with two lenses, set for a DVD, 635 nm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.635  # um
STOP = 3
EPD = 0.17  # no value depends on it
DISTANCE = 15.154  # of the object

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-0.70672, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.081, 0.0067031, -0.0042797, 0.023602, -0.0076855, 0.0, 4.8711e-05, 0.0, 0.00046208),
    5: (-11.225, 0.0080457, -0.0078604, 0.053359, -0.041948, 0.0, 0.013052, 0.0, -0.0024357),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (117.284, 1.4, 1.5383),  # 1
    (-9.257, 6.0, None),
    (INF, 0.0, None),
    (1.638, 1.7, 1.5383),
    (-6.793, 1.3, None),  # 5
    (INF, 0.6, 1.58),
    (INF, 0.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6192021B1/table-14-dvd")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
out["mag"] = magnification(lens)
out["image"] = None  # this program cannot calculate it
print(json.dumps(out))
