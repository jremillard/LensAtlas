"""Camera lens, 12 elements, 99.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (0.0, 8.669e-07, 9.23e-11, 2.783e-14, -9.209e-16, 1.576e-18, -8.587e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (-1883.6, 4.7, 1.54075),
    (101.45, 3.14, None),
    (127.72, 15.68, 1.61803),
    (-281.84, 0.2, None),  # 5
    (66.355, 14.78, 1.43876),
    (202.42, 0.1, None),
    (113.83, 4.85, 1.80527),
    (89.125, 14.959, None),
    (52.33, 14.19, 1.75704),  # 10
    (381.29, 7.54, None),
    (-230.02127, 2.8, 1.61344),
    (29.64, 16.343, None),
    (INF, 18.938, None),
    (-27.582, 2.97, 1.61344),  # 15
    (285.92, 12.52, 1.69104),
    (-41.867, 0.55, None),
    (188.36, 8.18, 1.69104),
    (-76.076, 0.1, None),
    (110.6, 10.69, 1.60303),  # 20
    (-46.305, 2.8, 1.65416),
    (153.99, 1.0, None),
    (73.918, 4.22, 1.49702),
    (158.49, 40.123, None),
    (INF, -0.000867, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7446944B2/lens-table-4")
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
