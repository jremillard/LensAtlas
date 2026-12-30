"""Zoom lens, 9 elements, 24.7 to 48.5 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d16, d17
    1: (21.4418, 0.0661, 39.5235),
    2: (9.2069, 5.223, 44.319),
    3: (1.0401, 9.223, 53.3635),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.1417, -8.0152e-06, -4.9345e-08, 8.9054e-11, -5.5232e-13),
}  # fmt: skip


def rows(d7, d16, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (61.18, 1.8, 1.64),  # 1
        (20.75, 0.05, 1.49712),
        (17.844, 5.0, None),
        (46.626, 1.8, 1.713),
        (19.042, 7.3, None),  # 5
        (25.03, 2.8, 1.80458),
        (40.504, d7, None),
        (31.677, 2.6, 1.66755),
        (-310.911, 4.55, None),
        (21.893, 4.3, 1.6968),  # 10
        (-96.965, 0.4, None),
        (-43.791, 5.45, 1.86074),
        (20.581, 0.9, None),
        (56.236, 1.0, 1.84042),
        (17.272, 5.35, 1.59507),  # 15
        (-21.414, d16, None),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5329402A/embodiment-1")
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
