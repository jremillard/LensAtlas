"""Zoom lens, 7 elements, 3.33 to 10 mm, f/2.8 to 5.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d10, d12, d18
    1: (6.53, 0.8, 1.62, 0.4931012),
    2: (3.4, 1.74, 3.82, 0.4448083),
    3: (0.8, 4.98, 3.17, 0.3650199),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.003353, -0.00013909, 2.9292e-06),
    4: (0.0, -0.00037319, -2.0287e-05, -2.9914e-05),
    6: (0.0, -0.0010997, -6.8993e-05, -7.0612e-05),
    10: (0.0, 0.016914, 0.0023905, 0.001524),
    12: (0.0, 0.0044861, -0.0020142, 0.0002967),
    14: (0.0, 0.0014744, 9.6921e-05, -6.2413e-06),
}  # fmt: skip


def rows(d4, d10, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-11.89, 0.5, 1.6204),  # 1
        (2.98, 0.88, None),
        (5.23, 0.88, 1.7552),
        (13.77, d4, None),
        (INF, 0.0, None),  # 5
        (2.79, 1.02, 1.6385),
        (-17.17, 0.1, None),
        (7.32, 0.79, 1.6204),
        (-5.9, 0.5, 1.74),
        (3.9, d10, None),  # 10
        (-28.77, 0.5, 1.4875),
        (4.65, d12, None),
        (8.95, 1.45, 1.6204),
        (-5.55, 0.1, None),
        (INF, 1.44, 1.5477),  # 15
        (INF, 0.8, None),
        (INF, 0.6, 1.5163),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7042651B2/embodiment-11")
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
