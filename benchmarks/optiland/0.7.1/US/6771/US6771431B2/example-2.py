"""Zoom lens, 9 elements, 1 to 2.88 mm, f/2.87 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d14, d19
    1: (2.83, 0.83, 0.410252),
    2: (0.8, 2.14, 0.401883),
    3: (0.28, 3.09, 0.403585),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.132227, -0.11474, -0.104956, -0.17162, -0.226487),
}  # fmt: skip


def rows(d8, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (5.137, 0.44, 1.772499),  # 1
        (-53.451, 0.07, None),
        (8.156, 0.15, 1.712995),
        (1.815, 0.53, None),
        (-6.491, 0.15, 1.670029),  # 5
        (1.561, 0.38, None),
        (1.931, 0.33, 1.84666),
        (3.509, d8, None),
        (0.842, 0.4, 1.74013),
        (2.563, 0.1, 1.805181),  # 10
        (0.774, 0.18, None),
        (INF, 0.09, None),
        (3.209, 0.25, 1.772499),
        (-3.092, d14, None),
        (8.08, 0.3, 1.772499),  # 15
        (-2.321, 0.09, 1.84666),
        (-5.875, 0.52, None),
        (INF, 0.36, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6771431B2/example-2")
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
