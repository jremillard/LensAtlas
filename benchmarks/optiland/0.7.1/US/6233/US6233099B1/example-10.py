"""Zoom lens, 5 elements, 6.06 to 18.01 mm, f/2.85 to 5.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (12.71, 2.8, 6.22, 0.850044),
    2: (3.92, 1.56, 11.39, 0.855644),
    3: (0.8, 0.8, 17.12, 0.831268),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.000262463, 1.0608e-05, 9.71387e-08, -1.5262e-09),
    11: (0.0, 0.0014367, -0.000176772, 4.9357e-05, -4.16761e-06),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-161.459, 1.3, 1.738266),  # 1
        (5.716, 0.91, None),
        (8.211, 1.8, 1.848578),
        (13.0, d4, None),
        (5.717, 2.2, 1.624997),  # 5
        (-45.271, 0.8, None),
        (INF, 1.2, None),
        (-6.178, 1.5, 1.846659),
        (-22.53, d9, None),
        (9.008, 2.5, 1.583126),  # 10
        (-25.0, d11, None),
        (INF, 3.0, 1.51633),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6233099B1/example-10")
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
