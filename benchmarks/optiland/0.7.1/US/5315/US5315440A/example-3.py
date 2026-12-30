"""Zoom lens, 6 elements, 36 to 77 mm, f/4.4 to 6.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (9.65, 14.33369),
    2: (3.42, 36.37965),
    3: (0.05, 61.91033),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -7.8e-05, 2.267e-06, 2.616e-08, 4.634e-10, -8.507e-12, -4.889e-14),
    2: (0.0, 2.022e-06, 2.554e-06, 2.212e-08, 7.913e-10, -4.3e-12, -1.361e-13),
    4: (0.0, -1.698e-05, -1.968e-07, -3.402e-10, 1.31e-10, -7.463e-14, -5.706e-14),
    11: (-1.0, 1.654e-05, -1.717e-07, -1.062e-09, -4.571e-12, -1.848e-14, 1.134e-15),
    12: (-1.0, 3.965e-05, -1.21e-07, -6.236e-09, 3.44e-12, 2.935e-13, -3.494e-16),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-28.22, 1.38, 1.5949),  # 1
        (-26.38, 0.04, None),
        (INF, 5.22, None),
        (-30.32, 1.38, 1.5949),
        (35.63, 0.14, None),  # 5
        (34.98, 3.2, 1.4938),
        (-19.43, 0.1, None),
        (424.75, 3.2, 1.4938),
        (-15.21, d9, None),
        (-30.75, 3.38, 1.5949),  # 10
        (-13.02, 2.61, None),
        (-9.6, 1.84, 1.5387),
        (51.62, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5315440A/example-3")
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
out["back_1"] = None  # this program cannot calculate it
out["back_2"] = None  # this program cannot calculate it
out["back_3"] = None  # this program cannot calculate it
print(json.dumps(out))
