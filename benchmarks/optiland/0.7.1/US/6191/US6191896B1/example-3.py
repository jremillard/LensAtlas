"""Zoom lens, 7 elements, 4.4 to 11 mm, f/2.8 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15, d17
    1: (5.98, 0.7, 2.8, 0.8, 2.437372),
    2: (2.25, 1.7, 1.8, 3.45, 2.422445),
    3: (0.8, 2.7, 0.8, 6.14, 2.333031),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000569394, 3.49652e-05, -4.54411e-06, 1.18831e-07),
    15: (0.0, 0.00327203, 0.000135228, -2.19414e-05, 1.41772e-06),
}  # fmt: skip


def rows(d6, d11, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (49.456, 1.63, 1.846659),  # 1
        (-63.039, 0.2, None),
        (38.338, 1.0, 1.731271),
        (6.0, 1.78, None),
        (-24.948, 1.0, 1.66532),  # 5
        (8.68, d6, None),
        (16.559, 2.5, 1.487),
        (-7.743, 0.2, None),
        (4.507, 1.47, 1.487),
        (71.146, 0.7, None),  # 10
        (INF, d11, None),
        (-10.16, 1.0, 1.731623),
        (13.142, d13, None),
        (5.24, 1.82, 1.583126),
        (-891.564, d15, None),  # 15
        (INF, 3.0, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6191896B1/example-3")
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
