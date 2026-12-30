"""Zoom lens, 5 elements, 2.49 to 4.75 mm, f/2.87 to 3.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.12  # no value depends on it

POSITIONS = {  # d5, d8, d11, d13
    1: (5.222, 0.9, 2.126, 0.9880251),
    2: (2.441, 4.007, 1.8, 0.9727942),
    3: (0.827, 5.562, 1.859, 0.9555977),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.3591807, 0.0005378562, -4.157615e-05, 1.564847e-05, -7.562599e-07),
    7: (-3.4325882, 0.0003362041, 0.0001331683, -2.554408e-05, 4.363894e-07),
    10: (11.485404, -0.005600831, -0.0001623345, -7.061015e-06, 1.264245e-06),
    11: (-6.4962016, 6.513158e-06, -5.137632e-06, 3.529252e-07, 2.47752e-08),
}  # fmt: skip


def rows(d5, d8, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (9.984, 1.25, 1.50914),  # 1
        (3.271, 1.85, None),
        (16.03, 5.22, 1.50914),
        (11.101, 0.1, None),
        (INF, d5, None),  # 5
        (INF, 0.0, None),
        (6.756, 1.6, 1.50914),
        (-6.318, d8, None),
        (INF, 0.0, None),
        (7.412, 1.2, 1.50914),  # 10
        (-8.973, d11, None),
        (INF, 1.2, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6980369B2/embodiment-2")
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
