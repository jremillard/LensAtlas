"""Zoom lens, 15 elements, 7.5 to 86 mm, f/2.1 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d12, d22, d26, d30
    1: (1.0, 34.166, 1.0, 1.0, 2.026485),
    2: (56.319, 4.25, 3.613, 6.745, 2.044265),
    3: (60.499, 1.0, 1.086, 18.339, 2.063353),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -2.6006e-05, -1.2948e-08, -6.9799e-10),
    20: (0.0, 0.00039398, 3.3896e-06, 1.1071e-07),
    26: (0.0, -5.3134e-05, -5.9377e-07, 3.0506e-09),
}  # fmt: skip


def rows(d5, d12, d22, d26, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (90.273, 1.2, 1.83304),  # 1
        (50.609, 6.584, 1.4931),
        (491.903, 0.1, None),
        (50.212, 5.97, 1.4931),
        (293.841, d5, None),  # 5
        (53.739, 0.8, 1.7545),
        (11.112, 7.57, None),
        (-105.475, 0.8, 1.76442),
        (16.958, 6.473, 1.77039),
        (-22.262, 0.563, None),  # 10
        (-19.229, 0.8, 1.84666),
        (-140.106, d12, None),
        (INF, 0.8, None),
        (14.098, 2.18, 1.83255),
        (75.309, 4.215, None),  # 15
        (13.256, 3.141, 1.7107),
        (-15.268, 0.8, 1.80992),
        (7.879, 0.274, None),
        (7.0, 1.461, 1.5251),
        (13.82, 3.133, None),  # 20
        (21.375, 1.301, 1.7985),
        (2254.283, d22, None),
        (2109.616, 0.8, 1.64794),
        (9.838, 2.907, None),
        (21.069, 1.316, 1.7985),  # 25
        (59.731, d26, None),
        (21.61, 1.71, 1.84666),
        (97.515, 1.154, None),
        (INF, 3.0, 1.5168),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6449433B2/example-9")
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
