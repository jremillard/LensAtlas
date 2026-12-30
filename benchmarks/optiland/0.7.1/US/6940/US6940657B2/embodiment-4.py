"""Zoom lens, 6 elements, 28.94 to 96.65 mm, f/4.9 to 13.6. Optiland 0.7.1.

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
    1: (1.01, 8.65, 8.010204),
    2: (5.12, 4.13, 25.680058),
    3: (11.02, 1.22, 54.141158),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (2.5393, -0.00024205, -6.2724e-06, 2.7182e-07, -1.1754e-08),
    10: (0.0, -5.9701e-05, -2.4651e-07, 8.1006e-09, 1.8527e-11),
    11: (0.0, -0.00016433, 1.9935e-08, -3.9685e-09, 7.245e-11),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-18.804, 1.0, 1.7847),  # 1
        (-45.235, 0.15, None),
        (27.068, 2.86, 1.51742),
        (-26.5957, d4, None),
        (INF, 3.0, None),  # 5
        (-13.144, 3.56, 1.52542),
        (-12.254, 0.29, None),
        (-20.399, 3.54, 1.56883),
        (-9.55, d9, None),
        (-331.76, 2.35, 1.52542),  # 10
        (-162.0, 3.26, None),
        (-12.141, 1.5, 1.788),
        (479.737, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6940657B2/embodiment-4")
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
