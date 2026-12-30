"""Zoom viewfinder, angular magnification 0.3 to 0.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9
    1: (3.242, 10.112, 1.0),
    2: (4.465, 2.44, 7.447),
    3: (2.5, 0.972, 10.898),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (3.307603, -0.0001940226, -4.862763e-05, 0.0, 0.0),
    3: (-110.0, -0.00191646, -9.219066e-06, -2.553352e-05, 1.840787e-06),
    4: (-42.95365, 0.003469372, -0.0006871324, 4.514409e-05, -1.027063e-06),
    5: (-39.56304, 0.001503123, -0.0001595635, 7.511646e-06, -1.436564e-07),
    12: (-100.0, 0.002863686, -0.0001916809, 6.066814e-06, -6.78115e-08),
}  # fmt: skip


def rows(d2, d4, d9):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (21.04, 1.1, 1.492),  # 1
        (11.111, d2, None),
        (-100.0, 1.3, 1.492),
        (8.891, d4, None),
        (12.384, 1.71, 1.73077),  # 5
        (-10.32, 0.08, None),
        (-9.288, 0.85, 1.84666),
        (76.422, 2.31, 1.48749),
        (-6.318, d9, None),
        (INF, 14.3, 1.5168),  # 10
        (INF, 0.7, None),
        (9.953, 2.0, 1.492),
        (49.911, 4.06, None),
        (INF, 25.3, 1.5168),
        (INF, 1.9, None),  # 15
        (29.168, 3.64, 1.67003),
        (-7.798, 0.92, 1.74077),
        (-23.121, 17.49, None),
        (INF, 0.0, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5721638A/embodiment-4")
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
    lens.fields.add(y=1)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def angular_magnification(lens):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    _, u = lens.paraxial.chief_ray()
    return abs(value(u[-2]) / value(u[0]))


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["gamma_1"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
