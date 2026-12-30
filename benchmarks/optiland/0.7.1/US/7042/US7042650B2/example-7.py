"""Zoom lens, 6 elements, 5.6 to 21.3 mm, f/2.95 to 4.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d2, d9, d15
    1: (27.719, 1.0, 1.001113),
    2: (4.808, 12.25, 1.001824),
    3: (1.846, 17.785, 1.001346),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00062293, 2.2312e-05, -2.6635e-07, 9.6658e-10),
    2: (0.0, -0.00092271, 1.0117e-05, 5.9055e-07, -1.3036e-08),
    6: (0.0, -0.00068242, 4.2598e-05, -3.668e-06, 1.8704e-07),
    7: (0.0, -0.00032785, 6.3607e-05, -5.5179e-06, 2.8183e-07),
    12: (0.0, 0.00057448, -0.00028415, 2.625e-05, -1.1729e-06),
    13: (0.0, 0.0026346, -0.00043696, 3.3701e-05, -1.2629e-06),
}  # fmt: skip


def rows(d2, d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-35.24, 1.2, 1.4931),  # 1
        (8.469, d2, None),
        (8.794, 2.582, 1.74754),
        (-25.73, 0.6, None),
        (INF, 0.6, None),  # 5
        (-42.662, 0.8, 1.84666),
        (17.339, 8.811, None),
        (18.677, 2.126, 1.78578),
        (-72.376, d9, None),
        (21.04, 0.8, 1.7985),  # 10
        (6.402, 0.115, None),
        (5.787, 3.146, 1.5251),
        (69.497, 1.0, None),
        (INF, 2.0, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7042650B2/example-7")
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
