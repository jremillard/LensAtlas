"""Zoom lens, 7 elements, 5.4 to 10.5 mm, f/2.73 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d13, d17
    1: (10.621, 1.0, 2.023732),
    2: (5.34, 3.398, 2.035675),
    3: (1.5, 6.919, 1.995388),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00035342, 7.1258e-07, 3.3647e-07),
    14: (0.0, -0.00023473, 4.3912e-06, 1.0409e-07),
}  # fmt: skip


def rows(d6, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (14.718, 0.65, 1.7545),  # 1
        (6.639, 1.307, None),
        (11.594, 1.4, 1.5251),
        (5.294, 1.465, None),
        (6.937, 1.858, 1.84759),  # 5
        (10.034, d6, None),
        (INF, 1.5, None),
        (6.969, 2.905, 1.85),
        (-11.743, 0.21, None),
        (-8.399, 1.855, 1.72131),  # 10
        (5.522, 0.4, None),
        (11.032, 2.012, 1.7545),
        (-21.657, d13, None),
        (8.536, 3.241, 1.5251),
        (29.006, 0.676, None),  # 15
        (INF, 3.4, 1.54426),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6456443B2/example-7")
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
