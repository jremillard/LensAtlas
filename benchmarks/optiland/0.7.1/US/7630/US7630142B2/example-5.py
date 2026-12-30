"""Zoom lens, 13 elements, 5.93 to 58.25 mm, f/3.33 to 5.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d14, d19, d22, d24
    1: (0.52, 13.77, 8.65, 0.61, 3.8, 8.71),
    2: (10.75, 3.68, 1.17, 4.1, 5.21, 11.28),
    3: (17.93, 0.51, 0.99, 7.05, 11.91, 1.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -1.76939e-05, 1.02257e-07, -4.28415e-10, -2.96963e-11),
    5: (0.0, 3.87596e-06, 3.06743e-07, -5.34413e-09, 5.29943e-12),
    7: (0.0, -0.000692555, -3.29478e-06, -2.53249e-09, -2.34006e-08),
    15: (0.0, -0.000130651, 1.26048e-06, -2.17108e-08, -8.42116e-13),
    16: (0.0, 0.000123948, 1.55067e-06, -1.91419e-08, 2.70402e-12),
    24: (0.0, 0.000103984, -5.6043e-07, -1.90947e-08, 4.68567e-10),
}  # fmt: skip


def rows(d5, d10, d14, d19, d22, d24):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (10000.0, 1.22, 1.84666),  # 1
        (54.315, 2.28, 1.48749),
        (-168.262, 0.15, None),
        (17.458, 3.92, 1.51633),
        (-80.401, d5, None),  # 5
        (-41.373, 0.85, 1.7432),
        (5.913, 2.74, None),
        (-18.988, 0.63, 1.6968),
        (-2001.711, 1.44, 1.92286),
        (-32.133, d10, None),  # 10
        (INF, 0.98, None),
        (119.255, 1.27, 1.6668),
        (-37.684, 11.0, None),
        (INF, d14, None),
        (11.075, 4.48, 1.497),  # 15
        (-12.821, 0.15, None),
        (-48.898, 0.75, 1.883),
        (22.8, 1.79, 1.6727),
        (-1864.706, d19, None),
        (14.504, 3.12, 1.497),  # 20
        (-24.9, 0.7, 1.90366),
        (12.079, d22, None),
        (20.827, 2.71, 1.58313),
        (-21.022, d24, None),
        (INF, 0.85, 1.54771),  # 25
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.6, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7630142B2/example-5")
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
