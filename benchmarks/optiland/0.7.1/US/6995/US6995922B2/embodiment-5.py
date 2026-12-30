"""Zoom lens, 8 elements, 5.0531 to 14.559 mm, f/2.8571 to 4.3824. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16, d21
    1: (1.39683, 6.5226, 6.17797, 1.99996, 1.49982, 1.20004),
    2: (3.62796, 4.28823, 3.16502, 5.00758, 1.5007, 1.20279),
    3: (6.5203, 1.39914, 1.39955, 6.78212, 1.4961, 1.19989),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0005191, -3.7399e-06, 2.0145e-08),
    3: (0.0, -0.00044104, -3.3553e-06, 5.4885e-09),
    5: (0.0, 3.4042e-05, 6.7454e-05, -3.4996e-06),
    6: (0.0, -0.0028172, 0.00013308, -1.9143e-05),
    10: (0.0, -0.00023186, -2.1538e-06, 7.9488e-07),
    11: (0.0, 0.00026973, 1.5248e-05, 3.1261e-07),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-11.7854, 10.5, 1.58423),  # 1
        (INF, 0.165, None),
        (7.8008, 3.0, 1.56907),
        (-49.142, d4, None),
        (-9.3686, 0.8, 1.8061),  # 5
        (3.8996, 0.5, None),
        (6.3672, 2.1, 1.80518),
        (-47.8945, d8, None),
        (INF, d9, None),
        (10.2138, 6.2294, 1.6935),  # 10
        (-10.9309, 0.165, None),
        (8.6046, 2.09, 1.58913),
        (-99.9521, 0.66, 1.84666),
        (5.1954, d14, None),
        (7.1426, 2.0, 1.51633),  # 15
        (29.6189, d16, None),
        (INF, 1.32, 1.51633),
        (INF, 1.4795, 1.54771),
        (INF, 0.33, None),
        (INF, 0.825, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995922B2/embodiment-5")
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
