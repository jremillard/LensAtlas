"""Zoom lens, 11 elements, 1 to 16.26 mm, f/1.65 to 2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d16, d21, d27
    1: (0.17, 6.91, 2.84, 0.36, 0.26016),
    2: (5.71, 1.37, 1.81, 1.4, 0.253637),
    3: (6.77, 0.31, 2.84, 0.36, 0.261007),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (5.08441, -0.00303317, 0.000139008, -0.000158091, 2.50754e-05),
    17: (12.5182, -0.00133045, -0.000315692, 0.000146895, -2.60503e-05),
}  # fmt: skip


def rows(d5, d13, d16, d21, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (14.762, 0.31, 1.84666),  # 1
        (7.082, 1.02, 1.603112),
        (-73.397, 0.04, None),
        (6.358, 0.58, 1.719995),
        (16.698, d5, None),  # 5
        (8.119, 0.16, 1.882997),
        (1.46, 0.69, None),
        (-3.981, 0.15, 1.804),
        (11.327, 0.11, None),
        (3.505, 0.6, 1.84666),  # 10
        (-7.006, 0.03, None),
        (-5.594, 0.15, 1.772499),
        (29.656, d13, None),
        (INF, 2.55, None),
        (7.82, 0.64, 1.583126),  # 15
        (-51.413, d16, None),
        (10.287, 0.55, 1.583126),
        (-12.951, 0.03, None),
        (4.319, 0.18, 1.84666),
        (2.506, 0.95, 1.48749),  # 20
        (-13.939, d21, None),
        (INF, 0.36, 1.51633),
        (INF, 0.73, None),
        (INF, 0.25, 1.55),
        (INF, 3.64, 1.58913),  # 25
        (INF, 0.44, 1.52),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6084722A/example-8")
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
