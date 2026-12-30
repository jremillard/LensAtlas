"""Zoom lens, 7 elements, 4.5 to 12.9 mm, f/2.1 to 3.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # d8, d13, d15, d17
    1: (11.029, 1.37, 4.129, 0.7509651),
    2: (3.671, 6.91, 3.385, 1.030376),
    3: (0.998, 12.832, 2.697, 0.7561721),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.00043313297, -0.00010070798, 8.412683e-06, -2.6384097e-07),
    6: (0.0, -0.00030789841, -0.00011170196, 6.6705245e-06, -2.4941305e-07),
    13: (0.0, 0.0015633769, 5.1050129e-05, 2.4266581e-07, 6.7988002e-07),
    14: (0.0, -0.0012218564, 0.00025134426, -5.3931767e-05, 4.379432e-06),
    15: (0.0, 0.00094953834, -2.7258786e-05, 2.8920117e-06, 0.0),
}  # fmt: skip


def rows(d8, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (131.891, 0.8, 1.51742),  # 1
        (11.659, 1.65, None),
        (INF, 8.0, 1.84666),
        (INF, 1.5, None),
        (35.321, 0.8, 1.522),  # 5
        (4.893, 1.276, None),
        (7.568, 2.0, 1.84666),
        (12.453, d8, None),
        (INF, 0.65, None),
        (5.991, 4.909, 1.7545),  # 10
        (-9.32, 0.01, 1.514),
        (-9.32, 1.4, 1.84666),
        (26.705, d13, None),
        (-16.667, 3.678, 1.5251),
        (-6.042, d15, None),  # 15
        (INF, 1.5, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6728482B2/example-1")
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
