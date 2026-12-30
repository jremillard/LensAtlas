"""Projector zoom lens, 13 elements, 48.1 to 72 mm, f/2.3 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d17, d26
    1: (13.074, 4.003, 12.477, 17.30963),
    2: (6.869, 12.354, 10.332, 17.62699),
    3: (2.4, 22.619, 4.535, 17.23907),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    24: (0.0, 1.439e-06, -6.687e-10, 5.434e-13, -2.383e-16),
}  # fmt: skip


def rows(d6, d12, d17, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (129.38, 4.8, 1.7552),  # 1
        (-284.402, 0.2, None),
        (60.627, 2.0, 1.48749),
        (23.012, 9.9, None),
        (-34.395, 2.0, 1.65844),  # 5
        (319.003, d6, None),
        (68.818, 9.3, 1.717),
        (-24.0, 3.5, 1.84666),
        (-57.974, 2.3, None),
        (78.554, 4.9, 1.7859),  # 10
        (-137.438, 0.2, None),
        (INF, d12, None),
        (-215.319, 5.6, 1.84666),
        (-31.574, 2.0, 1.60342),
        (151.399, 6.4, None),  # 15
        (-30.221, 2.0, 1.58144),
        (-177.271, d17, None),
        (-71.205, 2.0, 1.84666),
        (42.078, 10.9, 1.48749),
        (-51.061, 2.9, None),  # 20
        (232.565, 4.6, 1.62041),
        (-422.88, 0.2, None),
        (82.043, 12.0, 1.72342),
        (-76.183, 0.0, None),
        (INF, 44.0, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6075653A/lens-table-5")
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
