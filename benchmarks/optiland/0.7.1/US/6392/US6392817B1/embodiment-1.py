"""Zoom lens, 10 elements, 1 to 2.83 mm, f/2.88 to 2.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d18, d22
    1: (0.14, 1.09, 0.56, 0.81, 0.416003),
    2: (0.68, 0.56, 0.38, 0.99, 0.414154),
    3: (1.03, 0.2, 0.38, 0.99, 0.423957),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (-17.8442, -0.0181708, 0.088996, -2.48568, 24.0532, -45.1092),
    18: (-3.20254, 0.0149323, 0.0399194, -0.127077, -0.0750519, 0.938343),
}  # fmt: skip


def rows(d5, d10, d13, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (4.676, 0.16, 1.84666),  # 1
        (2.483, 0.85, 1.48749),
        (-19.772, 0.03, None),
        (2.066, 0.52, 1.772499),
        (7.758, d5, None),  # 5
        (48.727, 0.09, 1.882997),
        (0.678, 0.32, None),
        (-2.975, 0.08, 1.517417),
        (0.763, 0.37, 1.84666),
        (3.243, d10, None),  # 10
        (1.712, 0.23, 1.58313),
        (-2.689, 0.14, None),
        (INF, d13, None),
        (-2.949, 0.08, 1.84666),
        (1.574, 0.32, 1.712995),  # 15
        (-3.564, 0.02, None),
        (2.936, 0.29, 1.6935),
        (-2.06, d18, None),
        (INF, 0.19, 1.5168),
        (INF, 0.2, 1.55232),  # 20
        (INF, 0.12, 1.55671),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6392817B1/embodiment-1")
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
