"""Zoom lens, 10 elements, 2.255 to 21.3154 mm, f/1.7 to 2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.11  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17, d19
    1: (0.77, 8.8922, 3.9433, 4.2589, 1.190137),
    2: (7.7987, 1.8636, 1.3145, 6.8877, 1.190034),
    3: (8.7622, 0.9, 1.8267, 6.3755, 1.17959),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -6.58e-06, -2.063e-07, 0.0, 0.0),
    11: (0.0, -0.0004352, 1.329e-05, -9.963e-06, 8.832e-07),
    14: (0.0, -0.001439, -5.343e-06, 6.045e-06, -7.214e-07),
}  # fmt: skip


def rows(d5, d10, d13, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (49.7268, 0.85, 1.84666),  # 1
        (15.6957, 2.7439, 1.58913),
        (-36.3411, 0.2, None),
        (10.0642, 1.9019, 1.6935),
        (31.4532, d5, None),  # 5
        (46.3108, 0.6, 1.835),
        (3.499, 1.3895, None),
        (-4.5693, 0.6, 1.7725),
        (4.1432, 1.222, 1.84666),
        (-63.731, d10, None),  # 10
        (8.1389, 1.0752, 1.58313),
        (-71.35, 2.0, None),
        (INF, d13, None),
        (7.6725, 0.9818, 1.58313),
        (INF, 0.6, 1.84666),  # 15
        (6.574, 1.7577, 1.6968),
        (-8.1483, d17, None),
        (INF, 1.2, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6342973B1/example-9")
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
