"""Laser scanning lens, 1 element, 199.01 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.78  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-47.819, -7.2053e-06, 1.2274e-09, 4.1432e-13, 9.3289e-17, 3.4668e-19, 1.0868e-23),
    2: (-8.5331, -3.7404e-06, 4.1983e-10, -5.5201e-13, -3.793e-17, 1.3604e-19, -8.481e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-233.9, 28.67, 1.5722),  # 1
    (-80.007, 108.0, None),  # 2
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5563729A/embodiment-17")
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
out["h"] = None  # this program cannot calculate it
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
