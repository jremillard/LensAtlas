"""Zoom lens with a lens pair in front that corrects camera shake, 10 elements, 37.9 to 107 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d16, d20
    1: (2.5, 13.538, 7.059023),
    2: (9.281, 7.094, 22.18152),
    3: (17.763, 2.0, 42.70851),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 2.3301727e-06, 1.2235027e-08, -1.1539892e-10, 6.1206229e-13, -8.6583795e-16),
    9: (0.0, -0.0001066884, 6.5794475e-08, -3.0296544e-09, 1.5488483e-11, -6.8126753e-15),
    11: (0.0, 1.9501904e-05, 1.967976e-06, 1.7263757e-08, 4.4427887e-11, 1.5765695e-13),
    15: (0.0, 1.5471185e-05, -2.2085946e-07, -8.5576839e-09, 1.2778241e-11, 1.2024363e-13),
    17: (0.0, 3.255336e-05, -4.5499756e-07, 9.8116623e-09, -9.6690819e-11, 4.5863179e-13),
    19: (0.0, 5.19335e-05, 1.3296847e-07, 3.0176792e-09, -1.8781503e-11, 1.3524501e-13),
}  # fmt: skip


def rows(d8, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (45.729, 3.892, 1.5251),  # 1
        (-500.0, 0.8, None),
        (-500.0, 1.2, 1.5251),
        (43.478, 2.108, None),
        (45.249, 1.4, 1.84666),  # 5
        (34.554, 0.6, None),
        (19.472, 4.8, 1.4931),
        (111.288, d8, None),
        (159.975, 1.563, 1.72),
        (9.346, 1.875, 1.67339),  # 10
        (14.707, 1.938, None),
        (INF, 1.25, None),
        (23.35, 1.438, 1.8335),
        (16.949, 4.8, 1.51728),
        (-10.609, 0.188, None),  # 15
        (INF, d16, None),
        (-45.439, 3.8, 1.84666),
        (-29.178, 3.45, None),
        (-11.467, 1.4, 1.6968),
        (-602.199, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5387999A/embodiment-6")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
