"""Projection television lens with 6 lenses, two of them plastic, for a curved tube, embodiment 4. Optiland 0.7.1.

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
DISTANCE = 661.07  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.94727, -3.50375e-07, -1.92018e-09, 9.50511e-13, -8.42531e-17),
    4: (-1.991047, 3.2686e-07, -1.05073e-09, 5.17851e-13, 2.22091e-16),
    9: (8.294777, -5.37153e-07, 1.56844e-09, 2.74623e-12, -1.48515e-15),
    10: (-2.996045, -4.25158e-08, 1.14049e-09, 2.92992e-12, -9.31682e-16),
    11: (0.361044, -3.46948e-06, 5.96141e-09, -6.59211e-12, 3.03604e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (273.59, 5.54, 1.62443),  # 1
    (161.39, 0.18, None),
    (60.58, 6.0, 1.49425),
    (85.14, 18.55, None),
    (58.54, 11.61, 1.59161),  # 5
    (399.48, 6.77, None),
    (194.92, 8.71, 1.59161),
    (-160.79, 9.86, None),
    (-122.49, 6.0, 1.49425),
    (-67.27, 26.12, None),  # 10
    (-39.98, 3.77, 1.62443),
    (-43.82, 7.1, 1.42601),
    (INF, 14.1, 1.5398),
    (-350.0, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5572364A/table-1-4")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
