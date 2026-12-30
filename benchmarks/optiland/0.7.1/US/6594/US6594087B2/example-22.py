"""Zoom lens, 17 elements, 7.26 to 74.748 mm, f/2.8 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d14, d17, d22, d25, d30
    1: (1.61417, 44.70529, 17.54504, 1.5, 10.82401, 4.5479),
    2: (10.64862, 23.26327, 10.44417, 7.82981, 10.71984, 5.42312),
    3: (30.774, 13.31755, 7.81832, 12.5154, 7.99123, 6.092),
    4: (47.23205, 6.20175, 5.52178, 16.74044, 5.55224, 6.60249),
    5: (58.71613, 2.00079, 1.09606, 22.56134, 4.75986, 5.99969),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 2.1755e-05, 7.8908e-08, -3.9978e-10, 1.3455e-12),
    18: (0.0, -1.6485e-05, 1.0262e-08, -3.9805e-10, 3.5368e-12),
    26: (0.0, -1.4825e-05, -5.9281e-08, 7.7542e-10, -4.4522e-12),
}  # fmt: skip


def rows(d6, d14, d17, d22, d25, d30):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (131.877, 2.6, 1.84666),  # 1
        (77.6142, 0.2, None),
        (80.851, 6.3796, 1.497),
        (-2977.8302, 0.2, None),
        (67.0321, 5.0727, 1.6968),  # 5
        (266.3144, d6, None),
        (1181.5043, 1.7, 1.7725),
        (17.1175, 8.6482, None),
        (-77.8867, 0.2, 1.53508),
        (-246.1158, 1.3, 1.7725),  # 10
        (430.0786, 4.1745, None),
        (-24.0715, 1.179, 1.48749),
        (-346.532, 4.4844, 1.84666),
        (-42.2965, d14, None),
        (-13.2198, 1.3, 1.7725),  # 15
        (-14.992, 1.0969, None),
        (INF, d17, None),
        (23.9865, 5.3859, 1.497),
        (-62.7302, 0.4217, None),
        (65.9532, 1.101, 1.8061),  # 20
        (18.5852, 5.1465, 1.497),
        (-44.8828, d22, None),
        (-97.1974, 0.9, 1.51633),
        (13.4425, 3.084, 1.84666),
        (18.2242, d25, None),  # 25
        (22.8739, 4.4524, 1.497),
        (-32.9476, 0.15, None),
        (111.9927, 3.9237, 1.618),
        (-19.6931, 1.0, 1.84666),
        (-150.1546, d30, None),  # 30
        (INF, 16.0, 1.51633),
        (INF, 1.0, None),
        (INF, 2.6, 1.54771),
        (INF, 1.0, None),
        (INF, 0.75, 1.51633),  # 35
        (INF, 1.24, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6594087B2/example-22")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
