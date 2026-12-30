"""Lens of an optical disc drive, one aspheric element, f = 5 mm, NA 0.45, magnification -1/6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.25  # no value depends on it
DISTANCE = 34.193  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.020895, -0.000827778, -3.28851e-05, -3.8753e-08, -1.79483e-07),
    2: (-50.8178, 0.00981605, -0.000805296, 2.93375e-05, 2.48865e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.1864, 6.76332, 1.78569),  # 1
    (-18.43667, 1.505, None),
    (INF, 1.2, 1.55),
    (INF, -1.998e-07, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4768867A/embodiment-5")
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
print(json.dumps(out))
