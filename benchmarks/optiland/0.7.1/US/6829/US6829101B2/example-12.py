"""Zoom lens, 7 elements, 4.49946 to 12.89906 mm, f/2.5943 to 4.5554. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (12.63777, 2.53628, 0.92173),
    2: (3.67812, 6.49668, 1.85245),
    3: (1.5, 12.98144, 0.99588),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0011025, 3.8561e-05, -4.3968e-06),
    8: (0.0, 0.0018035, -0.00023483, 1.2407e-05),
    9: (0.0, 0.00099312, -0.00019052, 3.477e-06),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (64.2184, 0.7, 1.8061),  # 1
        (4.6497, 2.0, None),
        (8.3957, 1.8, 1.84666),
        (19.5987, d4, None),
        (INF, 1.2, None),  # 5
        (132.5487, 0.7, 1.6968),
        (9.3894, 2.0, 1.618),
        (-7.9922, 0.15, None),
        (3.4987, 1.8, 1.7432),
        (6.9089, 0.7, 1.84666),  # 10
        (2.5638, d11, None),
        (18.7489, 1.8, 1.58913),
        (-19.7491, d13, None),
        (INF, 0.8, 1.51633),
        (INF, 1.5, 1.54771),  # 15
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 1.2099, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6829101B2/example-12")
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
