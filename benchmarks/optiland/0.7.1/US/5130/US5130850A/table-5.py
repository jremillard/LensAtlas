"""Projection television lens, 8 lenses, F/1.17, f = 158.212 mm. Optiland 0.7.1.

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
DISTANCE = 3300.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (2.483434, 8.72496e-08, 1.78884e-11, 4.66804e-15, -1.08017e-18),
    4: (2.097083, 2.02258e-07, 2.82199e-11, 6.69694e-15, -1.36763e-18),
    12: (11.814432, -6.72432e-07, -3.15628e-10, 1.47672e-14, -8.24551e-18),
    13: (-35.619087, -7.64418e-07, -3.52568e-10, 4.08794e-14, -8.29197e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (134.434, 20.0, 1.59162),  # 1
    (646.041, 1.383, None),
    (190.461, 8.084, 1.49425),
    (227.923, 27.875, None),
    (1970.836, 4.619, 1.62442),  # 5
    (155.864, 37.904, None),
    (113.496, 30.0, 1.59162),
    (-112.11, 4.619, 1.62443),
    (-1945.072, 14.975, None),
    (214.008, 16.786, 1.59162),  # 10
    (-1098.686, 42.167, None),
    (-2011.495, 8.263, 1.49425),
    (-275.753, 11.0, None),
    (-75.0, 3.66, 1.62443),
    (INF, 14.5, 1.40196),  # 15
    (INF, 14.5, 1.5398),
    (-550.0, 0.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5130850A/table-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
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
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
