"""Zoom lens, 8 elements, 6.2 to 16.1 mm, f/4.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.31  # no value depends on it

POSITIONS = {  # d6, d7, d15, d19
    1: (4.458, 3.7, 3.0, 0.435384),
    2: (0.852, 3.0, 6.252, 0.393727),
    3: (0.801, 0.5, 11.302, 0.286723),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.0010802, 1.5043e-05, -1.3724e-05, 1.2976e-06, -5.7816e-08),
}  # fmt: skip


def rows(d6, d7, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (9.715, 0.53, 1.77551),  # 1
        (4.889, 1.0, None),
        (8.623, 0.35, 1.713),
        (3.826, 0.9, None),
        (5.546, 1.2, 1.67339),  # 5
        (12.446, d6, None),
        (INF, d7, None),
        (5.871, 1.35, 1.58913),
        (-11.302, 0.1, None),
        (3.918, 1.25, 1.5168),  # 10
        (37.865, 0.4, None),
        (-9.897, 0.8, 1.80741),
        (3.5, 0.6, None),
        (58.47, 0.9, 1.59551),
        (-7.371, d15, None),  # 15
        (INF, 4.0, 1.5168),
        (INF, 1.0, None),
        (11.745, 1.1, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5872660A/embodiment-1")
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
