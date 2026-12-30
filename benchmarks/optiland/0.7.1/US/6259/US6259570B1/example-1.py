"""Reproduction lens, 3 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.6452009, -1.002311e-06, -1.048839e-09, -2.510659e-12),
    2: (-9.8186767, 1.493939e-05, 1.158324e-09, 1.99226e-13),
    3: (1.8169001, -8.721766e-06, 2.844802e-10, 2.323274e-13),
    4: (-0.2636648, -1.813194e-06, 5.182259e-10, 3.473458e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.89, 20.34, 1.4923),  # 1
    (83.2, 2.3, None),
    (-31.23, 3.62, 1.5883),
    (67.82, 0.36, None),
    (INF, 10.3, None),  # 5
    (206.94, 8.29, 1.7162),
    (-50.44, 79.2574, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6259570B1/example-1")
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
print(json.dumps(out))
