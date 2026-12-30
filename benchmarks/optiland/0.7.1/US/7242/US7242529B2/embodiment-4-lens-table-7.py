"""Zoom lens, 11 elements, 6.49 to 18.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.32  # no value depends on it

POSITIONS = {  # d7, d12, d15, d22, d28
    1: (0.5, 10.95, 6.12, 3.41, 0.610798),
    2: (7.72, 3.73, 2.96, 6.57, 0.564178),
    3: (9.75, 1.7, 1.99, 7.54, 0.581897),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (-0.71144, -1.2613e-05, 1.007e-07, -1.3841e-08, 0.0, 0.0),
    21: (1.0788, -3.2958e-05, 1.019e-05, -2.2416e-06, 1.1743e-07, 0.0),
    22: (0.64119, 0.0012035, -1.0692e-05, 3.1632e-06, -2.2666e-07, 1.3318e-08),
    23: (1.0237, -0.0018873, -5.1911e-05, 5.541e-06, -6.8991e-07, 1.1048e-08),
    24: (0.021971, -0.0017664, 4.0635e-05, -1.1093e-06, -6.986e-09, -8.5621e-10),
}  # fmt: skip


def rows(d7, d12, d15, d22, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (27.288, 0.6, 1.84666),  # 1
        (9.135, 2.4, None),
        (INF, 3.9, 1.69895),
        (INF, 3.9, 1.69895),
        (INF, 0.2, None),  # 5
        (20.863, 1.96, 1.7725),
        (-20.863, d7, None),
        (-30.65, 0.5, 1.7725),
        (12.757, 0.56, None),
        (-43.74, 0.5, 1.6968),  # 10
        (8.89, 1.11, 1.84666),
        (42.87, d12, None),
        (INF, 0.65, None),
        (9.33, 1.6, 1.58913),
        (40.542, d15, None),  # 15
        (12.256, 1.53, 1.6968),
        (-93.92, 0.2, None),
        (7.335, 2.19, 1.48749),
        (-30.95, 0.7, 1.84666),
        (8.533, 0.92, None),  # 20
        (10.882, 1.75, 1.5247),
        (10.128, d22, None),
        (-11.511, 3.35, 1.5247),
        (-9.203, 0.25, None),
        (INF, 1.48, 1.51633),  # 25
        (INF, 0.6, None),
        (INF, 0.5, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7242529B2/embodiment-4-lens-table-7")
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
