"""Projection zoom lens, 16 elements, 17.07 to 22.19 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.85  # no value depends on it

POSITIONS = {  # d2, d6, d11, d13, d15, d16, d19, d22, d27
    1: (15.0, 9.807, 73.692, 1.0, 15.65, 10.771, 2.0, 3.431, 1.771),
    2: (15.0, 9.807, 56.695, 6.781, 21.913, 6.785, 2.0, 4.256, 9.887),
    3: (15.0, 9.807, 40.92, 13.643, 27.244, 1.5, 4.428, 4.115, 16.467),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 3.2562e-06, -1.3734e-09, 7.3466e-13, -2.4597e-16, 4.1909e-20),
    2: (0.0, 1.516e-07, -1.5062e-10, -6.6596e-14, -5.1488e-18, 1.3933e-20),
    3: (0.0, -2.8023e-06, 1.0718e-09, 5.2307e-13, -1.2994e-15, 7.2947e-19),
}  # fmt: skip


def rows(d2, d6, d11, d13, d15, d16, d19, d22, d27):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (281.0701, 4.5, 1.51633),  # 1
        (89.9997, d2, None),
        (69.5903, 2.6, 1.713),
        (28.198, 15.0, None),
        (-50.324, 2.0, 1.497),  # 5
        (54.6731, d6, None),
        (-162.0133, 2.0, 1.744),
        (170.5988, 6.32, None),
        (111.3648, 2.3, 1.92286),
        (62.4022, 11.2, 1.673),  # 10
        (-54.563, d11, None),
        (67.2229, 3.3, 1.58913),
        (139.6246, d13, None),
        (82.4854, 3.6, 1.80518),
        (3012.0525, d15, None),  # 15
        (INF, d16, None),
        (10000.0, 3.7, 1.51633),
        (-37.303, 1.3, 1.90366),
        (-62.0826, d19, None),
        (-699.1085, 1.2, 1.90366),  # 20
        (28.2983, 5.9, 1.51633),
        (-52.6089, d22, None),
        (-25.8871, 1.3, 1.90366),
        (66.3159, 5.75, 1.51633),
        (-48.8725, 1.16, None),  # 25
        (214.0115, 8.75, 1.497),
        (-29.8524, d27, None),
        (88.4603, 5.0, 1.80809),
        (-217.2189, 5.0, None),
        (INF, 37.0, 1.51633),  # 30
        (INF, 4.0, None),
        (INF, 19.5, 1.80518),
        (INF, 6.52, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10012815B2/example-3")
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
