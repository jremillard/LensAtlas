"""Zoom lens, 12 elements, 5.96 to 56.31 mm, f/2.88 to 4.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d13, d16, d22, d26, d28
    1: (1.09, 10.9, 3.96, 7.76, 6.49, 0.495523),
    2: (8.5, 4.12, 1.52, 13.33, 10.13, 0.495853),
    3: (17.76, 1.6, 0.65, 22.82, 4.03, 0.502316),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (15.1736, 0.000185461, -9.02884e-07, -3.10691e-08, 1.1955e-09, -1.22545e-11),
    15: (4.53019, -3.09819e-05, 3.23536e-09, -1.36e-07, 2.22415e-09, 0.0),
    17: (-0.440287, -4.81219e-05, -2.43245e-06, 3.65244e-07, -1.28667e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d16, d22, d26, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (29.084, 1.3, 1.805181),  # 1
        (19.623, 4.4, 1.496999),
        (692.725, 0.15, None),
        (22.287, 2.65, 1.603112),
        (83.412, d5, None),  # 5
        (-44.328, 0.65, 1.882997),
        (7.975, 2.4, None),
        (INF, 8.8, 2.0033),
        (INF, 0.1, None),
        (108.169, 0.55, 1.772499),  # 10
        (9.326, 0.47, None),
        (9.564, 1.55, 1.92286),
        (20.893, d13, None),
        (INF, 1.0, None),
        (23.802, 1.0, 1.772499),  # 15
        (44.427, d16, None),
        (7.635, 2.15, 1.693501),
        (59.45, 1.53, None),
        (17.036, 0.55, 1.84666),
        (6.502, 0.75, None),  # 20
        (25.637, 1.2, 1.603112),
        (-34.014, d22, None),
        (18.301, 2.7, 1.603112),
        (-16.384, 0.3, None),
        (-17.932, 0.55, 1.92286),  # 25
        (-32.789, d26, None),
        (INF, 2.0, 1.51633),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7688519B2/example-1")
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
