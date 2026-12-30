"""Zoom lens, 11 elements, 28.8 to 101.37 mm, f/4.6 to 9.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d15, d21
    1: (11.14, 1.05, 9.05, 7.507625),
    2: (8.25, 4.32, 3.33, 26.728852),
    3: (0.81, 7.17, 0.82, 54.551375),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (4.913, -0.0001102, -9.315e-07, -7.563e-09),
    14: (1.189, 2.333e-05, 2.482e-07, 4.317e-10),
}  # fmt: skip


def rows(d5, d8, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-573.58, 2.2, 1.5927),  # 1
        (-52.1, 0.8, None),
        (-33.07, 1.2, 1.8348),
        (29.9, 2.5, 1.84665),
        (959.06, d5, None),  # 5
        (18.95, 0.9, 1.84665),
        (13.05, 3.8, 1.48749),
        (-30.77, d8, None),
        (INF, 3.43, None),
        (-23.97, 1.13, 1.80518),  # 10
        (-81.04, 0.37, None),
        (-43.64, 6.83, 1.69679),
        (-12.52, 0.2, None),
        (-19.81, 2.5, 1.58312),
        (-16.6, d15, None),  # 15
        (-30.85, 2.7, 1.8081),
        (-19.09, 1.18, None),
        (-31.69, 1.3, 1.77249),
        (-98.62, 3.84, None),
        (-16.03, 1.5, 1.77249),  # 20
        (142.27, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5523888A/example-12")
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
