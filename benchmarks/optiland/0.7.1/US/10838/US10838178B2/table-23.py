"""Miniature camera lens, 6 elements, 1.407 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.07  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.0031346, -0.00015902, 1.2542e-06, 5.3177e-08, 0.0),
    4: (0.0, 0.0056022, -0.00015964, -1.434e-05, 3.9426e-05, -6.8962e-06),
    5: (0.0, -0.004505, 0.00038933, -0.00017346, 1.3536e-05, 0.0),
    6: (0.0, 0.00060523, 0.00014028, -1.799e-05, 2.4343e-06, 0.0),
    8: (0.0, 0.0027048, -0.00010313, 0.00017257, -1.3905e-05, 0.0),
    9: (0.0, 0.023799, -0.0062918, 0.0015517, -0.00014574, 0.0),
    10: (0.0, -0.0020156, -0.005922, 0.001344, -0.00013783, 0.0),
    11: (0.0, -0.021565, 0.00042991, 3.1232e-05, -2.0325e-05, 0.0),
    12: (0.0, -0.0098439, 6.6088e-05, 7.1416e-05, -6.8059e-06, 0.0),
    13: (0.0, 0.0054562, 0.00056331, -3.7914e-05, 1.3595e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.909, 1.5, 1.7725),  # 1
    (5.645, 2.612, None),
    (5000.0, 0.71, 1.544),
    (2.83, 2.878, None),
    (-5.137, 2.0, 1.64),  # 5
    (-3.603, 1.926, None),
    (INF, 0.85, None),
    (4.604, 1.7, 1.544),
    (-2.975, 0.224, None),
    (-5.53, 0.64, 1.64),  # 10
    (2.752, 0.308, None),
    (3.339, 2.9, 1.59201),
    (-3.082, 0.16, None),
    (INF, 0.7, 1.5168),
    (INF, 1.898, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10838178B2/table-23")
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
