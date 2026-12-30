"""Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 5.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (22.386, 49.600804),
    2: (12.032, 61.037298),
    3: (4.5, 76.752825),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 3.4031e-05, -1.7182e-07, 3.0987e-09, -2.4871e-11, 1.0178e-13),
    3: (0.0, -0.00012202, -3.1271e-07, -3.149e-09, -2.9994e-11, -1.6632e-14),
    4: (0.0, -9.8484e-05, -9.5738e-08, -2.8269e-09, 3.5579e-13, 8.8664e-14),
    6: (0.0, 2.9648e-05, -8.7e-08, 6.3475e-10, -8.9505e-12, 1.6923e-14),
    7: (0.0, 7.9437e-05, -1.6094e-07, -1.966e-09, 8.0089e-13, 1.4915e-14),
    8: (0.0, 9.3842e-05, 8.8525e-08, 1.113e-10, -5.4513e-12, -7.7578e-15),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (451.321, 1.5, 1.7425),  # 1
        (18.646, 5.796, None),
        (700.982, 4.189, 1.75),
        (-82.317, d4, None),
        (17.447, 6.964, 1.5817),  # 5
        (-83.164, 5.45, None),
        (-37.619, 5.8, 1.8335),
        (-111.015, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5283693A/embodiment-17")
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
