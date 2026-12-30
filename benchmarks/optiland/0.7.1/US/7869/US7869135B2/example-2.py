"""Zoom lens, 7 elements, 18.65 to 53.36 mm, f/3.49 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.93  # no value depends on it

POSITIONS = {  # d6, d15, d16
    1: (35.92, 0.0, 35.303975),
    2: (12.97, 5.35, 43.541386),
    3: (1.2, 13.2, 55.638279),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -2.00487e-05, -8.64259e-08, 1.23905e-10, -2.38767e-12),
}  # fmt: skip


def rows(d6, d15, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (34.86, 1.5, 1.696797),  # 1
        (17.34, 6.52, None),
        (90.507, 1.2, 1.58),
        (15.693, 5.6, None),
        (23.402, 3.2, 1.755199),  # 5
        (46.615, d6, None),
        (26.177, 2.3, 1.570989),
        (1173.627, 1.09, None),
        (INF, 2.5, None),
        (22.003, 3.6, 1.570989),  # 10
        (-50.055, 0.27, None),
        (-33.363, 8.46, 1.740769),
        (17.878, 0.68, None),
        (43.918, 2.7, 1.581439),
        (-25.006, d15, None),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7869135B2/example-2")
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
