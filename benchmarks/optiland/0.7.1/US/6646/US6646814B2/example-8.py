"""Zoom lens, 14 elements, 9.16 to 35.3 mm, f/2 to 2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d12, d13, d19, d26, d32
    1: (1.13, 29.49, 11.25, 7.1, 6.27, 1.245445),
    2: (18.16, 12.46, 7.93, 7.57, 9.13, 1.243378),
    3: (28.36, 2.26, 1.46, 10.25, 12.91, 1.240066),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -1.2245e-05, -1.9046e-08, 2.2769e-10, -1.3373e-12),
    26: (0.0, 6.8898e-06, 6.0919e-09, -1.1582e-10, 4.1014e-13),
}  # fmt: skip


def rows(d5, d12, d13, d19, d26, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (82.273, 2.5, 1.84666),  # 1
        (51.0, 7.51, 1.618),
        (311.967, 0.2, None),
        (48.348, 5.24, 1.6968),
        (127.44, d5, None),  # 5
        (92.984, 1.86, 1.757),
        (12.801, 6.2, None),
        (INF, 1.44, 1.84666),
        (40.785, 2.6, None),
        (-87.048, 1.3, 1.48749),  # 10
        (18.302, 4.34, 1.80518),
        (INF, d12, None),
        (INF, d13, None),
        (41.36, 2.55, 1.84666),
        (110.2, 2.21, None),  # 15
        (20.73, 3.2, 1.6935),
        (-200.434, 0.15, None),
        (30.929, 1.12, 1.80518),
        (15.082, d19, None),
        (-11.234, 1.1, 1.80518),  # 20
        (-30.929, 3.29, 1.618),
        (-13.067, 0.15, None),
        (59.024, 3.33, 1.497),
        (-36.069, 0.15, None),
        (95.008, 2.53, 1.6935),  # 25
        (-74.694, d26, None),
        (INF, 17.0, 1.51633),
        (INF, 1.0, None),
        (INF, 1.6, 1.54771),
        (INF, 1.0, None),  # 30
        (INF, 0.75, 1.523),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6646814B2/example-8")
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
