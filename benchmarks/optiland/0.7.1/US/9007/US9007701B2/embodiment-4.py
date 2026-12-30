"""Miniature camera lens, 3 elements, 1.73 mm, f/2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.087  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -0.150074, -0.79234, -5.66877, 34.2366, -60.3003, -6.88757, 0.0),
    2: (0.0, 0.166049, -13.419, 104.907, -439.544, 2.97229e-05, 0.0, 0.0),
    4: (-1.0, 0.0272324, 2.37969, -22.7972, 82.3648, 2.95737e-05, 0.0, 0.0),
    5: (-1.0, -0.444818, 2.6485, -15.6963, 36.3029, -25.7814, -0.760273, 0.0),
    7: (-17.9356, -0.0982562, -1.2704, 1.98691, 9.51324, -50.0195, -10.4396, 162.333),
    8: (-1.0, -1.67723, 4.93515, -11.9649, 17.0356, -13.9618, 6.02624, 3.0288),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.741225, 0.25, 1.634),  # 1
    (0.430688, 0.254, None),
    (INF, -0.012, None),
    (1.543441, 0.858, 1.544),
    (-0.592594, -0.018, None),  # 5
    (INF, 0.062, None),
    (1.14814, 0.25, 1.64),
    (0.597352, 0.7, None),
    (INF, 0.3, 1.517),
    (INF, 0.449, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9007701B2/embodiment-4")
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
