"""Viewfinder for a compact camera, 5 parts, magnification 0.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.006179, -0.0001096, 0.0),
    2: (0.0, 0.002186, 0.0009391, 0.0),
    4: (0.0, -0.002007, 2.694e-05, 0.0),
    5: (0.0, 0.001288, -6.073e-05, 6.481e-06),
    10: (0.0, -9.653e-05, -9.117e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-7.189, 1.5, 1.4917),  # 1
    (7.63, 4.8, None),
    (INF, 4.0, None),
    (17.43, 3.4, 1.49171),
    (-4.338, 2.8, None),  # 5
    (INF, 14.0, 1.5247),
    (-25.0, 2.0, None),
    (INF, 25.0, 1.5709),
    (INF, 0.2, None),
    (27.63, 2.5, 1.49171),  # 10
    (-14.37, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6052541A/example-4")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f2_over_f1"] = None  # this program cannot calculate it
out["D_over_f1"] = None  # this program cannot calculate it
out["fe_over_R7"] = None  # this program cannot calculate it
print(json.dumps(out))
