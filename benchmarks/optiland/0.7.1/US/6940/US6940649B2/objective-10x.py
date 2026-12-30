"""Plastic microscope objective, 10x, NA 0.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 3
EPD = 0.13  # no value depends on it
DISTANCE = 2.45906  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.680295, 0.013191, -0.22886, 0.139609, -0.250285, -0.18807, 0.193763),
    2: (-1.029351, -0.008797, 0.017236, 0.007808, -0.223224, 0.160689, -0.274339),
    3: (0.0, -0.018549, -0.010249, -0.303999, 1.369745, 11.245778, -59.7839958),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.973107, 1.415926, 1.4934),  # 1
    (-2.882275, 0.7648311, None),
    (INF, 0.1, 1.4934),
    (INF, 25.83517, None),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6940649B2/objective-10x")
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
print(json.dumps(out))
