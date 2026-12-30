"""Miniature camera lens, 5 elements, 3.45 mm, f/1.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.7534, -0.0064646, 0.004785, 0.00074552, -0.0025798, 0.0010405, -0.00015427, 0.0, 0.0, 0.0),
    2: (-11.6425, -0.023842, 0.0040408, -0.0016229, 0.00013805, -3.7593e-05, 0.0, 0.0, 0.0, 0.0),
    4: (-11.6995, 0.095075, -0.16068, 0.13843, -0.09486, 0.045987, -0.015098, 0.0031569, -0.00034536, 0.0),
    5: (0.0058, -0.019571, -0.076945, 0.14762, -0.24248, 0.24431, -0.15125, 0.055971, -0.011345, 0.00096839),
    6: (-72.7368, -0.051932, 0.04439, -0.15569, 0.21893, -0.19773, 0.10149, -0.026265, 0.0026648, 0.0),
    7: (0.0, -0.026116, -0.054676, 0.085933, -0.089316, 0.048865, -0.01206, 0.00062304, 0.00022105, -2.7514e-05),
    8: (-1.0, 0.29939, -0.48565, 0.54621, -0.41377, 0.21957, -0.076078, 0.015333, -0.0015098, 4.648e-05),
    9: (-0.9265, 0.066937, -0.041243, -0.0031449, 0.045038, -0.046088, 0.025675, -0.0084675, 0.0015042, -0.00010887),
    10: (-3.0467, -0.1157, 0.096893, -0.065342, 0.029289, -0.008783, 0.0017289, -0.00021172, 1.4518e-05, -4.2418e-07),
    11: (-1.6613, -0.13975, 0.092559, -0.047597, 0.016626, -0.0038554, 0.00057691, -5.3111e-05, 2.7212e-06, -5.9136e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.7269, 0.5575, 1.633),  # 1
    (2.877, 0.2036, None),
    (INF, 0.1015, None),
    (1.9817, 0.5088, 1.633),
    (2.6718, 0.575, None),  # 5
    (31.6851, 0.5675, 1.633),
    (-3.9953, 0.5934, None),
    (-1.0161, 0.3929, 1.633),
    (-1.1887, 0.03, None),
    (1.4893, 0.7399, 1.633),  # 10
    (1.3791, 0.5398, None),
    (INF, 0.21, 1.517),
    (INF, 0.58, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11662557B2/example-3")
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
