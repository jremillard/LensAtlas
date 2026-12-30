"""Zoom lens, 10 elements, 4.5 to 12.9 mm, f/2 to 3.74. Optiland 0.7.1.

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

POSITIONS = {  # d6, d10, d15, d17, d19
    1: (1.5, 10.55, 3.186, 2.712, 0.7505965),
    2: (3.42, 4.249, 8.555, 1.724, 0.7508738),
    3: (1.5, 1.028, 13.974, 1.447, 0.749325),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.00015428275, -4.2877249e-05, 1.579397e-07, -2.0720675e-08),
    10: (0.0, -6.4995991e-05, 1.7094079e-05, -1.6152162e-08, 0.0),
    15: (0.0, 0.0013775987, 4.7166979e-05, 2.0857832e-06, 2.3951237e-07),
    16: (0.0, -0.0020963217, 7.4122201e-05, -1.1877575e-05, 5.3768544e-07),
    17: (0.0, 8.0770597e-05, 4.2148914e-06, 6.0309537e-08, 0.0),
}  # fmt: skip


def rows(d6, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (33.725, 0.8, 1.85),  # 1
        (11.351, 1.2, None),
        (25.554, 1.458, 1.7545),
        (37.693, 0.8, None),
        (INF, 8.2, 1.84666),  # 5
        (INF, d6, None),
        (97.822, 0.8, 1.5251),
        (5.111, 0.743, None),
        (6.467, 2.0, 1.84666),
        (10.975, d10, None),  # 10
        (INF, 0.65, None),
        (6.194, 5.604, 1.7545),
        (-6.781, 0.01, 1.514),
        (-6.781, 1.183, 1.84666),
        (38.043, d15, None),  # 15
        (-16.667, 3.812, 1.7725),
        (-5.893, d17, None),
        (INF, 1.5, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6728482B2/example-2")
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
