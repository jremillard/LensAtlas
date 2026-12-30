"""Projection lens, 17 elements, -12.4 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22  # not given in the patent
EPD = 0.62  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-5.609, 3.441e-05, -3.798e-07, 9.898e-10, -6.188e-12, 1.01e-14),
    2: (-0.4544, 8.402e-05, -1.196e-07, -1.241e-08, 4.265e-10, -9.531e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.948, 4.85, 1.693),  # 1
    (7.01, 3.3, None),
    (13.156, 2.21, 1.805),
    (24.194, 1.38, None),
    (-227.645, 6.0, 1.688),  # 5
    (10.261, 4.33, 1.788),
    (-18.411, 9.56, None),
    (-11.847, 1.48, 1.805),
    (708.273, 1.9, None),
    (-22.312, 3.73, 1.772),  # 10
    (-12.013, 0.5, None),
    (-81.905, 3.83, 1.772),
    (-22.103, 0.5, None),
    (55.88, 3.97, 1.696),
    (-69.76, 35.78, None),  # 15
    (-13.289, 7.0, 1.772),
    (-19.179, 1.23, None),
    (-67.392, 5.14, 1.696),
    (-29.305, 0.5, None),
    (26.402, 6.13, 1.834),  # 20
    (78.428, 28.29, None),
    (-12.813, 4.78, 1.805),
    (107.016, 0.85, None),
    (-53.535, 3.24, 1.805),
    (29.655, 7.8, 1.487),  # 25
    (-9.547, 1.1, 1.755),
    (-17.122, 0.5, None),
    (-80.069, 4.88, 1.595),
    (-17.861, 2.49, None),
    (46.209, 3.72, 1.808),  # 30
    (-148.016, 1.5, None),
    (INF, 31.74, 1.516),
    (INF, 7.5, 1.516),
    (INF, 19.5, 1.805),
    (INF, 7.581435, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9041848B2/example-3")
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
