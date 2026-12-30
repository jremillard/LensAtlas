"""Miniature camera lens, 4 elements, 1.79 mm, f/1.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.091  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-10.5245, 0.18836, -1.4805, 13.164, -73.771, 255.41, -555.55, 735.68, -542.16, 169.33),
    2: (-23.462, 0.69891, -8.3021, 44.206, -155.15, 351.31, -495.27, 402.05, -157.14, 15.554),
    3: (-13.7705, 0.85071, -7.093, 37.997, -175.83, 581.99, -1283.9, 1780.8, -1397.7, 470.3),
    4: (-13.0487, 0.3188, -0.70883, -1.4903, 3.3567, 6.1753, -29.725, 40.641, -24.386, 5.5314),
    5: (-99.0, 0.30128, -3.1529, 20.213, -85.02, 223.06, -364.38, 356.96, -190.21, 42.193),
    6: (-99.0, -3.2469, 14.948, -50.691, 118.51, -182.91, 176.94, -97.756, 24.924, -1.0824),
    7: (-4.7484, 0.68918, -3.3884, 7.9096, -14.613, 22.858, -27.353, 21.565, -9.6126, 1.8105),
    8: (-0.9976, 0.69917, -5.4904, 14.463, -23.281, 24.479, -16.904, 7.4058, -1.8708, 0.20779),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.41, 0.2145, 1.53),  # 1
    (1.1463, 0.1109, None),
    (1.0508, 0.3919, 1.63),
    (1.8263, 0.2402, None),
    (-4.6309, 0.5564, 1.53),  # 5
    (10.0, 0.0808, None),
    (0.5221, 0.2902, 1.63),
    (0.8362, 0.3671, None),
    (INF, 0.22, 1.51),
    (INF, 0.4706, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11971521B2/table-22")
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
