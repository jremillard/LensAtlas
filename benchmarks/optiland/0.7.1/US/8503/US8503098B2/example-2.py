"""Projection zoom lens, 9 elements, 0.9952 to 1.0947 mm, f/1.7 to 1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d16, d21
    1: (0.5988, 0.255, 0.0381, 0.001412701),
    2: (0.4712, 0.2707, 0.1499, 0.001267512),
    3: (0.3515, 0.2942, 0.2461, 0.001138458),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 0.05747111, 0.1570633, 0.06558479, -0.08217131, -0.04970768, 0.04790161, 0.005961544, -0.003836974),
    2: (0.0, 0.06877835, 0.1510939, 0.06363136, 0.00709524, -0.01181551, -0.04111874, -0.05816036, 0.08522348),
}  # fmt: skip


def rows(d4, d9, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-8.093, 0.2292, 1.491),  # 1
        (7.65, 0.4103, None),
        (12.751, 0.0917, 1.51633),
        (1.299, d4, None),
        (10.481, 0.2026, 1.84666),  # 5
        (-10.717, 1.1758, None),
        (INF, 0.3438, None),
        (1.385, 0.2606, 1.670029),
        (-6.841, d9, None),
        (1.841, 0.0764, 1.581439),  # 10
        (0.899, 0.3833, None),
        (-0.789, 0.0993, 1.8),
        (2.508, 0.435, 1.497),
        (-1.028, 0.0153, None),
        (5.507, 0.3416, 1.6779),  # 15
        (-1.931, d16, None),
        (2.134, 0.2361, 1.622992),
        (191.057, 0.5791, None),
        (INF, 1.505, 1.51633),
        (INF, 0.1452, 1.45846),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8503098B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
