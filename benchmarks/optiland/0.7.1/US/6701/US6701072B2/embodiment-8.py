"""Zoom lens, 7 elements, 28.97 to 96.6 mm, f/4.7 to 10.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (4.74, 10.27, 6.634336),
    2: (10.58, 5.01, 24.29411),
    3: (16.47, 1.82, 49.18897),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.00010799, -1.6005e-06, 3.4452e-08, -3.938e-10),
    11: (0.0, 2.2203e-05, -5.8143e-07, 1.6619e-09, 7.1387e-11),
    12: (0.0, 8.8451e-05, -3.9424e-07, -3.8883e-09, 3.1943e-11),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-29.7768, 1.8899, 1.84666),  # 1
        (-52.7651, 0.2019, None),
        (25.5153, 2.9286, 1.51633),
        (-64.042, d4, None),
        (INF, 1.3, None),  # 5
        (-11.5278, 3.0241, 1.7432),
        (-128.7452, 0.1, None),
        (25.893, 2.7924, 1.51742),
        (-18.6314, 0.256, None),
        (-180.6186, 2.7139, 1.58313),  # 10
        (-13.5685, d11, None),
        (-23.9637, 2.5, 1.52542),
        (-22.2265, 2.7767, None),
        (-11.9631, 1.6, 1.79952),
        (-196.1132, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6701072B2/embodiment-8")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
