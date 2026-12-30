"""Zoom lens, 6 elements, 5.8 to 17.4 mm, f/2.7 to 5.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (15.31, 3.31, 2.61, 0.002252),
    2: (7.28, 7.19, 2.41, 0.000608),
    3: (1.77, 14.62, 2.02, 0.002277),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.00017856, 6.7897e-06, 1.3e-07),
    4: (0.0, -0.0004654, 1.0007e-05, -1.2476e-07),
    6: (0.0, -0.00053913, 3.4168e-07, -2.7454e-07),
    7: (0.0, 0.00031635, -5.8681e-06, 5.4646e-07),
    11: (0.0, -7.1737e-05, 3.976e-06, -6.2015e-08),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-4107.78, 0.7, 1.83481),  # 1
        (6.869, 1.7, None),
        (16.029, 1.8, 1.76182),
        (-172.777, d4, None),
        (INF, 0.5, None),  # 5
        (6.254, 1.8, 1.58913),
        (-17.193, 0.2, None),
        (9.513, 1.8, 1.8061),
        (230.417, 1.8, 1.80518),
        (3.599, d10, None),  # 10
        (19.495, 1.9, 1.6935),
        (-16.655, d12, None),
        (INF, 2.0, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6917476B2/embodiment-8")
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
