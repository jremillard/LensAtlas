"""Zoom lens, 6 elements, 28.94 to 77.3 mm, f/4.8 to 11.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (1.44, 7.95, 8.24395),
    2: (4.84, 3.98, 22.135045),
    3: (9.11, 1.25, 42.794339),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (5.2247, -9.5233e-05, 0.0, 0.0, 5.6534e-09),
    10: (0.0, -2.2097e-05, 0.0, -1.7009e-09, 6.5248e-11),
    11: (0.0, -0.00010958, 0.0, -7.2602e-09, 7.0427e-11),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-18.904, 1.0, 1.72825),  # 1
        (-51.235, 0.15, None),
        (26.332, 2.86, 1.51823),
        (-26.332, d4, None),
        (INF, 3.0, None),  # 5
        (-13.6809, 3.42, 1.52542),
        (-12.458, 0.48, None),
        (-22.237, 4.12, 1.56883),
        (-9.936, d9, None),
        (-227.264, 2.43, 1.52542),  # 10
        (-99.5, 3.17, None),
        (-12.113, 1.5, 1.7859),
        (556.239, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6940657B2/embodiment-1")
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
