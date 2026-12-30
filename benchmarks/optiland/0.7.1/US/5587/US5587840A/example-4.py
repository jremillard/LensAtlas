"""Zoom lens, 5 elements, 29 to 101.45 mm, f/5.7 to 9.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9, d11
    1: (0.5, 3.35, 12.62, 5.867111),
    2: (9.16, 11.63, 5.52, 26.642262),
    3: (13.59, 15.31, 2.0, 58.238661),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 4.85137e-06, 3.98469e-08, -3.4623e-10, 1.62102e-12),
    9: (-2.9514, -9.54658e-06, -5.92173e-07, 2.16526e-08, -2.34397e-10),
    10: (-0.863229, 5.8248e-05, -2.31662e-07, 2.84595e-10, -4.12094e-12),
}  # fmt: skip


def rows(d2, d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (62.019, 1.2, 1.846659),  # 1
        (39.364, d2, None),
        (13.224, 3.04, 1.48749),
        (36.24, d4, None),
        (INF, 2.0, None),  # 5
        (-7.664, 1.65, 1.882997),
        (-9.145, 1.38, None),
        (33.352, 5.0, 1.48749),
        (-14.929, d9, None),
        (-11.5, 1.5, 1.743198),  # 10
        (-115.205, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5587840A/example-4")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
