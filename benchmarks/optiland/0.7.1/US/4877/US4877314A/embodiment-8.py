"""Endoscope objective, 6 elements, 1 mm, f/3.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.010137, -0.10189, 1.1959, -3.974, 0.00069975, -0.00013322, -1.5945e-05, 8.5493e-08, -1.655e-07, 1.6233e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.5304, 0.0979, 1.883),  # 1
    (INF, 0.0139, None),
    (INF, 0.6191, 1.883),
    (INF, 0.0093, None),
    (-0.3808, 0.0231, 1.51633),  # 5
    (0.1626, 0.0293, None),
    (INF, 0.0386, 1.883),
    (INF, 0.2171, None),
    (INF, 0.1249, 1.72916),
    (-0.2093, 0.0409, 1.84666),  # 10
    (-0.3084, 0.0116, None),
    (0.4202, 0.1534, 1.58913),
    (-0.2367, 0.0478, 1.84666),
    (-0.532, 0.0335, None),
    (INF, 0.054, 1.51633),  # 15
    (INF, 0.002361, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4877314A/embodiment-8")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
