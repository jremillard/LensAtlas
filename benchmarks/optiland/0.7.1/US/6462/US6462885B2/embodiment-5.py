"""Zoom lens, 16 elements, 29 to 101.5 mm, f/3.86 to 5.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d24, d30
    1: (1.8, 23.15, 10.14, 39.00865),
    2: (17.95, 10.02, 8.31, 55.844091),
    3: (36.6, 1.35, 8.09, 74.309698),
}

ASPHERES = {  # surface: K, A4, A6, A8
    24: (18111.2, 1.77443e-06, -2.39986e-08, -5.47733e-11),
}  # fmt: skip


def rows(d5, d13, d24, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (233.84, 1.8, 1.84666),  # 1
        (98.856, 6.0, 1.658296),
        (-305.171, 0.15, None),
        (51.919, 3.0, 1.603112),
        (80.974, d5, None),  # 5
        (33.135, 1.2, 1.850259),
        (14.698, 6.73, None),
        (-66.153, 1.0, 1.712995),
        (34.324, 0.2, None),
        (24.112, 4.2, 1.84666),  # 10
        (-131.824, 1.35, None),
        (-32.019, 1.0, 1.743198),
        (-263.558, d13, None),
        (INF, 1.0, None),
        (47.41, 0.9, 1.800999),  # 15
        (12.758, 4.3, 1.6779),
        (114.951, 0.2, None),
        (26.51, 3.0, 1.6779),
        (-125.081, 1.3, None),
        (-47.415, 3.0, 1.84666),  # 20
        (-18.117, 0.9, 1.717362),
        (-311.396, 1.8, None),
        (195.852, 1.8, 1.67),
        (7619.687, d24, None),
        (-30.835, 2.5, 1.568728),  # 25
        (-21.996, 0.2, None),
        (72.912, 4.8, 1.518206),
        (-28.835, 2.18, None),
        (-18.744, 1.4, 1.850259),
        (-51.138, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6462885B2/embodiment-5")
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
