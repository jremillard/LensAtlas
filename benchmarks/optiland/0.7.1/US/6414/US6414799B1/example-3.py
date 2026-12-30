"""Zoom lens, 14 elements, 9.099 to 35.998 mm, f/2.01 to 2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d12, d13, d19, d26, d32
    1: (1.006, 28.95, 12.005, 7.213, 1.5, 1.287503),
    2: (18.105, 11.85, 9.317, 7.088, 4.313, 1.284366),
    3: (28.36, 1.597, 1.499, 10.629, 8.589, 1.288577),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -1.3659e-05, -5.3156e-09, -2.4548e-11, 2.2544e-12),
    26: (0.0, 6.6763e-06, 3.7977e-08, -4.9995e-10, 2.3437e-12),
}  # fmt: skip


def rows(d5, d12, d13, d19, d26, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (74.1213, 2.5, 1.84666),  # 1
        (45.292, 7.6976, 1.618),
        (200.0, 0.15, None),
        (53.6322, 5.1636, 1.7725),
        (160.3763, d5, None),  # 5
        (86.4469, 1.8938, 1.7725),
        (12.9947, 6.5582, None),
        (-633.9388, 1.3849, 1.84666),
        (53.5036, 3.0086, None),
        (-70.1852, 1.3, 1.48749),  # 10
        (19.4251, 4.0971, 1.80518),
        (567.6091, d12, None),
        (INF, d13, None),
        (35.5332, 2.9155, 1.84666),
        (149.5334, 1.9951, None),  # 15
        (23.1874, 3.254, 1.6935),
        (-136.579, 0.1509, None),
        (54.2006, 1.1258, 1.80518),
        (17.211, d19, None),
        (-12.6096, 1.1, 1.80518),  # 20
        (-55.3792, 3.16, 1.618),
        (-15.6001, 0.15, None),
        (74.9447, 3.2661, 1.618),
        (-30.4739, 0.15, None),
        (124.0475, 2.5117, 1.6935),  # 25
        (-68.04, d26, None),
        (INF, 24.0, 1.51633),
        (INF, 1.0, None),
        (INF, 1.57, 1.54771),
        (INF, 1.0, None),  # 30
        (INF, 0.8, 1.523),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6414799B1/example-3")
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
