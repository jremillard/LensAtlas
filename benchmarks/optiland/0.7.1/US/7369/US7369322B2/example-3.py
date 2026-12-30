"""Zoom lens, 10 elements, 5.944 to 17.832 mm, f/3.22 to 5.097. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d8, d12, d17, d19, d23
    1: (6.508, 0.666, 6.873, 1.986, 2.428, 0.501553),
    2: (3.786, 3.388, 4.151, 1.22, 5.916, 0.499575),
    3: (0.5, 6.674, 0.865, 1.685, 8.737, 0.481283),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000265539, -3.71485e-06, -7.13538e-08, -5.84592e-10),
    13: (0.0, -0.000208802, -5.01986e-06, 6.01192e-07, -1.88329e-08),
    18: (0.0, 0.00078252, -0.000103934, 3.86834e-06, -1.273e-08),
    19: (0.0, 0.000939722, -0.000126571, 2.3415e-06, 5.29475e-08),
    20: (0.0, -1.46721e-05, 5.2704e-07, -1.11171e-08, 0.0),
    21: (0.0, 3.61472e-05, -1.40651e-07, 4.94206e-09, 0.0),
}  # fmt: skip


def rows(d4, d8, d12, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (805.689, 0.7, 1.7725),  # 1
        (6.999, 2.014, None),
        (INF, 6.5, 1.84666),
        (INF, d4, None),
        (38.155, 1.568, 1.497),  # 5
        (-13.756, 0.1, None),
        (9.744, 1.448, 1.58913),
        (728.675, d8, None),
        (-27.402, 1.158, 1.84666),
        (-6.435, 0.6, 1.883),  # 10
        (12.867, 0.558, None),
        (INF, d12, None),
        (14.229, 2.089, 1.58913),
        (-11.682, 0.3, None),
        (11.736, 2.422, 1.497),  # 15
        (-10.612, 0.688, 1.84666),
        (-49.3, d17, None),
        (40.057, 0.6, 1.6028),
        (5.413, d19, None),
        (382.466, 2.377, 1.6028),  # 20
        (-9.732, 4.818, None),
        (INF, 1.1, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7369322B2/example-3")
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
