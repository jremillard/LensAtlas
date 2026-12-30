"""Zoom lens, 8 elements, 39 to 88 mm, f/3.1 to 7. Optiland 0.7.1.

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

POSITIONS = {  # d9, d15
    1: (14.35, 7.770224),
    2: (3.94, 51.740798),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -4.37e-06, 3.67e-08, -1.16e-09, 8.25e-12),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (21.59, 2.69, 1.68893),  # 1
        (58.65, 2.21, None),
        (-19.46, 3.08, 1.834),
        (17.01, 3.68, 1.51633),
        (-31.2, 0.5, None),  # 5
        (62.43, 3.69, 1.58913),
        (-26.28, 0.15, None),
        (-219.02, 2.27, 1.58913),
        (-26.16, d9, None),
        (-33.09, 2.59, 1.68893),  # 10
        (-19.4, 3.79, None),
        (-16.53, 1.3, 1.713),
        (-52.3, 2.95, None),
        (-19.59, 1.3, 1.62299),
        (-106.41, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5113287A/example-3")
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
print(json.dumps(out))
