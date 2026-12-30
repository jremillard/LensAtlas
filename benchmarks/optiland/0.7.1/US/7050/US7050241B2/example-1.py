"""Zoom lens, 5 elements, 2.1617 to 6.269 mm, f/2.5612 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.11  # no value depends on it

POSITIONS = {  # d2, d9, d11, d13
    1: (5.301, 0.5, 0.697, 0.4985561),
    2: (3.003, 3.245, 0.249, 0.509048),
    3: (0.925, 5.447, 0.125, 0.4639832),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.002787, 0.0001742, -2.66e-05, 1.333e-06),
    4: (0.0, -0.01113, 0.003022, -0.003976, 0.0),
    5: (0.0, -0.004733, 0.0006366, -0.002595, 0.0),
    10: (0.0, 0.02244, -0.01338, 0.001181, 0.0003759),
    11: (0.0, 0.09392, -0.03677, 0.07253, -1.428e-05),
}  # fmt: skip


def rows(d2, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-4.64187, 5.169129, 1.5251),  # 1
        (INF, d2, None),
        (INF, 0.0, None),
        (4.47779, 0.840968, 1.78831),
        (-8.04192, 0.860871, None),  # 5
        (16.16451, 0.803065, 1.78831),
        (-6.60765, 0.108128, None),
        (-25.58769, 0.8, 1.7985),
        (1.84639, d9, None),
        (4.40972, 1.041193, 1.5251),  # 10
        (-2.07966, d11, None),
        (INF, 0.3, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7050241B2/example-1")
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
