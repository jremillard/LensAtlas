"""Lens of an optical disc drive, one aspheric element, f = 5 mm, NA 0.45, magnification -1/4.43. Optiland 0.7.1.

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
DISTANCE = 26.2712  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.0203679, -0.000910026, -3.30378e-05, 3.48365e-08, -1.76414e-07),
    2: (-62.3888, 0.00829197, -0.000464709, 4.09613e-05, 1.28071e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.20019, 6.85, 1.78569),  # 1
    (-17.14889, 1.7666, None),
    (INF, 1.2, 1.55),
    (INF, 3.0055e-06, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4768867A/embodiment-2")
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
