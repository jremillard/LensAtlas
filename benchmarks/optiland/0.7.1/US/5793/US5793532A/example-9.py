"""Zoom lens, 5 elements, 25 to 60 mm, f/4.65 to 8.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d9, d11
    1: (11.2884, 0.6, 15.4797, 6.498547),
    2: (9.1486, 1.6529, 10.5656, 21.432737),
    3: (2.9861, 2.4909, 9.9972, 34.781629),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 2.319e-05, -9.116e-10, 1.8546e-09, -3.98e-12),
    5: (0.0, -0.00014512, 9.3262e-07, -5.1591e-08, 1.1894e-09),
    8: (0.0, -1.3634e-05, 7.0718e-07, 1.5131e-08, -4.3673e-11),
    10: (0.0, -2.1212e-05, -2.8619e-06, 7.471e-08, -7.442e-10),
}  # fmt: skip


def rows(d2, d6, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-203.6267, 1.32, 1.72916),  # 1
        (28.0638, d2, None),
        (11.8769, 4.3, 1.60342),
        (-99.0234, 0.279, None),
        (-63.7894, 1.25, 1.80518),  # 5
        (14.5598, d6, None),
        (14.2753, 3.5, 1.53172),
        (-13.8534, 0.8, None),
        (INF, d9, None),
        (-9.9013, 1.8, 1.72916),  # 10
        (-31.0077, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793532A/example-9")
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
