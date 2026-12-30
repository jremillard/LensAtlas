"""Zoom lens, 7 elements, 3 to 9 mm, f/2.8 to 5.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.15  # no value depends on it

POSITIONS = {  # d4, d10, d12, d16
    1: (7.08, 0.23, 1.91, 0.735439),
    2: (2.79, 4.07, 0.9, 0.729241),
    3: (0.22, 6.51, 2.49, 0.697962),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.73, 1.40877e-06, 0.000125212, -9.63026e-06, 3.57391e-07),
    6: (0.181, -0.000350134, -9.65305e-05, 0.000152691, -3.81912e-05),
    8: (-19.376, -0.00133804, -0.00100926, 0.0, 0.0),
    12: (0.0, -0.000198092, 0.000158372, 0.0, 0.0),
    14: (0.0, 0.00478191, -0.000369614, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-39.641, 0.6, 1.6935),  # 1
        (3.758, 1.62, None),
        (7.085, 0.83, 1.84666),
        (13.743, d4, None),
        (INF, 0.1, None),  # 5
        (3.644, 1.36, 1.6935),
        (-23.518, 0.1, None),
        (8.588, 0.82, 1.788),
        (-3.659, 0.6, 1.68893),
        (2.8, d10, None),  # 10
        (4.441, 1.29, 1.497),
        (4.321, d12, None),
        (5.613, 1.2, 1.6935),
        (556.044, 0.22, None),
        (INF, 0.5, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7540671B2/example-6-lens-table-13")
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
