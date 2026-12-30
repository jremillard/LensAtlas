"""Zoom lens, 7 elements, 28.98 to 101.4 mm, f/4.6 to 8.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d13, d15
    1: (0.5, 3.21, 11.27, 6.366316),
    2: (6.31, 11.0, 5.35, 25.219402),
    3: (12.65, 14.85, 2.5, 49.802076),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-3.04508, 1.01667e-05, 4.23318e-07, 2.75211e-09, 5.55459e-11),
    14: (-0.341051, 0.000146581, 5.44786e-07, -6.67978e-09, 3.60238e-11),
}  # fmt: skip


def rows(d4, d6, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (135.322, 3.31, 1.48749),  # 1
        (-35.736, 0.1, None),
        (-35.369, 1.2, 1.846659),
        (-187.016, d4, None),
        (14.14, 2.56, 1.728249),  # 5
        (21.479, d6, None),
        (INF, 2.0, None),
        (-11.105, 1.0, 1.834),
        (-24.658, 0.33, None),
        (32.741, 3.53, 1.48749),  # 10
        (-19.784, 0.1, None),
        (4117.875, 3.5, 1.583126),
        (-15.006, d13, None),
        (-10.313, 1.5, 1.66532),
        (-4730.409, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5587840A/example-2")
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
