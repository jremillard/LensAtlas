"""Zoom lens, 7 elements, 39.135 to 101.834 mm, f/4.6 to 8.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (15.99, 7.000752),
    2: (7.66, 30.813511),
    3: (2.5, 69.196709),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.45927, 1.15156e-05, -6.4269e-08, 2.95151e-09, -1.90111e-11),
    10: (0.5294, -9.19464e-06, -4.02511e-08, -7.62756e-10, 2.3735e-12),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (14.953, 2.17, 1.56732),  # 1
        (29.138, 1.82, None),
        (-17.728, 1.5, 1.835),
        (14.462, 4.18, 1.58913),
        (-21.904, 0.7, None),  # 5
        (57.954, 3.5, 1.58313),
        (-17.41, 0.5, None),
        (INF, d8, None),
        (-83.199, 3.36, 1.70154),
        (-19.983, 2.46, None),  # 10
        (-13.845, 1.5, 1.7433),
        (-426.128, 2.94, None),
        (-21.051, 1.8, 1.5168),
        (-42.895, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-26")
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
