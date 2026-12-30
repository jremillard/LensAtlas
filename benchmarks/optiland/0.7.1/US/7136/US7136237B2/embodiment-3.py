"""Zoom lens, 12 elements, 7.22 to 27.06 mm, f/2.91 to 3.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.36  # no value depends on it

POSITIONS = {  # d3, d10, d17, d20, d25
    1: (0.6, 10.23, 3.86, 4.7, 0.8507435),
    2: (4.96, 2.67, 5.21, 10.12, 0.8405307),
    3: (8.87, 1.34, 10.1, 9.08, 0.8350021),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-2.024392e+22, 1.118695e-05, 1.3503961e-07, -5.252088e-10, 2.483281e-12),
    10: (-1609220000000000.0, 0.000392987, -5.70929e-07, 7.62621e-07, -2.32104e-08),
    12: (-2.40973, 0.000643096, -3.00634e-06, 4.12803e-07, -1.64138e-08),
    14: (-26.7342, -0.000763833, -3.48992e-05, 4.82542e-07, -1.12429e-07),
    18: (2.29377, 0.000158598, -1.68138e-05, 4.41247e-07, -3.03243e-09),
    19: (-7.49797, -0.000260615, 3.27338e-05, -8.99287e-07, 5.88968e-09),
}  # fmt: skip


def rows(d3, d10, d17, d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (16.85, 3.32, 1.6415),  # 1
        (-139.734, 0.05, 1.57159),
        (-3211.428, d3, None),
        (16.608, 0.75, 1.885),
        (5.119, 2.73, None),  # 5
        (-10.086, 0.7, 1.82097),
        (25.401, 0.17, None),
        (9.912, 1.59, 1.85715),
        (33.511, 0.05, 1.57159),
        (1216.901, d10, None),  # 10
        (INF, 0.24, None),
        (7.838, 1.47, 1.84511),
        (68.783, 3.1, None),
        (24.968, 0.05, 1.57159),
        (18.887, 1.63, 1.77924),  # 15
        (-7.624, 0.75, 1.85),
        (14.349, d17, None),
        (18.358, 0.05, 1.57159),
        (14.145, 1.74, 1.85388),
        (-199.785, d20, None),  # 20
        (INF, 1.2, 1.51633),
        (INF, 0.72, 1.55232),
        (INF, 0.8, None),
        (INF, 0.5, 1.50378),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7136237B2/embodiment-3")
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
