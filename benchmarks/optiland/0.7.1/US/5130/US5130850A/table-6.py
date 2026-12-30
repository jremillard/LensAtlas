"""Projection television lens, 8 lenses, F/1.17, f = 154.085 mm. Optiland 0.7.1.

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
DISTANCE = 3251.3  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (2.102844, 5.95756e-08, 2.30942e-11, 4.93011e-15, -1.27769e-18),
    4: (1.558791, 1.74913e-07, 4.03681e-11, 5.84889e-15, -1.37594e-18),
    12: (-49.96591, -9.83916e-07, -1.66624e-10, -2.74082e-14, -9.62109e-18),
    13: (-41.281257, -9.45896e-07, -2.33153e-10, 1.25368e-14, -9.48563e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (146.916, 20.0, 1.59162),  # 1
    (1044.694, 1.383, None),
    (169.709, 8.084, 1.49425),
    (195.844, 27.875, None),
    (4162.71, 4.619, 1.62442),  # 5
    (160.444, 37.437, None),
    (111.953, 30.0, 1.59162),
    (-108.288, 4.619, 1.62443),
    (-2172.475, 15.243, None),
    (224.015, 18.384, 1.59162),  # 10
    (-545.033, 40.75, None),
    (15810.384, 8.263, 1.49425),
    (-334.607, 11.0, None),
    (-75.0, 3.8, 1.62443),
    (INF, 14.1, 1.40196),  # 15
    (INF, 14.5, 1.5398),
    (-550.0, 0.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5130850A/table-6")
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
