"""Zoom lens, 18 elements, 25 to 488.41 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d16, d19
    1: (0.1, 119.62, 74.13),
    2: (118.29, 1.01, 74.55),
    3: (157.01, 35.87, 0.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -3.03e-07, -2.16e-10, -1.78e-12, -4.13e-14),
    21: (0.0, -1.62e-06, -8.04e-10, 7.05e-13, -3.55e-15),
    30: (0.0, 1.08e-05, -3.12e-09, 1.43e-10, -5.97e-13),
}  # fmt: skip


def rows(d8, d16, d19):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (132.99, 12.04, 1.487),  # 1
        (-5321.7, 0.15, None),
        (156.62, 0.9, 1.697),
        (79.28, 16.28, 1.439),
        (1353.19, 3.83, None),  # 5
        (-385.5, 0.9, 1.516),
        (124.15, 12.13, 1.439),
        (-457.55, d8, None),
        (95.89, 2.66, 1.883),
        (45.06, 2.85, None),  # 10
        (81.36, 0.9, 1.497),
        (32.85, 15.0, 1.801),
        (74.08, 4.95, None),
        (-71.66, 0.9, 1.497),
        (31.33, 5.62, 1.487),  # 15
        (171.83, d16, None),
        (-87.66, 0.9, 1.439),
        (24.74, 2.72, 1.516),
        (67.58, d19, None),
        (INF, 0.1, None),  # 20
        (44.1, 9.73, 1.439),
        (-30.82, 0.9, 1.613),
        (-92.84, 0.1, None),
        (40.34, 7.0, 1.439),
        (-64.31, 3.4, None),  # 25
        (54.14, 3.18, 1.497),
        (-192.9, 0.9, 1.652),
        (43.9, 3.42, None),
        (-49.62, 29.2, 1.487),
        (-287.98, 11.0, None),  # 30
        (INF, 33.0, 1.608589),
        (INF, 13.2, 1.517),
        (INF, 8.27, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9535237B2/example-2")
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
print(json.dumps(out))
