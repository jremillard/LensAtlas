"""Zoom lens, 12 elements, 4.16 to 66.37 mm, f/2 to f/3.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22
    1: (0.46, 18.8, 9.04, 7.578),
    2: (17.65, 1.61, 10.78, 5.848),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12
    14: (-6.88486, 0.0050733, 0.0001112, -1.801387e-06, 1.96797e-07, -1.49004e-08, 3.32099e-10),
}  # fmt: skip


def rows(d5, d13, d19, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (42.554, 1.0, 1.84666),  # 1
        (20.481, 5.0, 1.696797),
        (509.922, 0.5, None),
        (20.65, 2.8, 1.772499),
        (56.456, d5, None),  # 5
        (39.422, 0.6, 1.882997),
        (5.519, 3.0, None),
        (-17.085, 0.6, 1.882997),
        (62.642, 0.3, None),
        (9.742, 3.0, 1.84666),  # 10
        (-16.25, 0.2, None),
        (-11.91, 0.6, 1.785896),
        (15.84, d13, None),
        (16.357, 1.8, 1.74013),
        (142.777, 1.5, None),  # 15
        (INF, 2.0, None),
        (35.978, 0.6, 1.84666),
        (10.976, 2.5, 1.51633),
        (-17.404, d19, None),
        (12.697, 2.5, 1.696797),  # 20
        (-9.883, 0.6, 1.834),
        (-95.156, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7768714B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
print(json.dumps(out))
