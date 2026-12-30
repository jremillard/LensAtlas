"""Camera lens, 5 elements, 15.908 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.79  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.7933, 0.00030421, 1.016e-05, -5.0428e-08, 9.5409e-10, -3.4494e-11),
    2: (-1.093, 0.00030023, 7.2448e-06, 2.6079e-08, 8.1206e-10, 4.8022e-12),
    9: (5.5363, 0.00024654, 1.2168e-06, 1.9132e-07, -9.8778e-09, 2.2207e-10),
    10: (21.3948, 0.00033386, 1.5573e-06, 1.0879e-07, -7.3063e-10, -2.6058e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-10.7488, 2.9733, 1.74),  # 1
    (-12.8647, -0.4026, None),
    (INF, 5.5931, None),
    (-150.0, 3.0, 1.6),
    (-10.1586, 0.3908, None),  # 5
    (10.3575, 3.7877, 1.62),
    (-18.8635, 2.5381, 1.67),
    (5.9409, 4.141, None),
    (15.5613, 3.5281, 1.75),
    (22.2277, 0.6389, None),  # 10
    (INF, 1.05, 1.52),
    (INF, 3.1538, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12422649B2/table-37")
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
