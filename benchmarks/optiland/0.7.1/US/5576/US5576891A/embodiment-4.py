"""Zoom lens, 7 elements, 39.012 to 101.586 mm, f/4.6 to 9.2. Optiland 0.7.1.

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

POSITIONS = {  # d9, d15
    1: (16.44, 7.450425),
    2: (7.84, 31.900875),
    3: (2.5, 71.434719),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.17104, 6.18063e-06, 1.2153e-07, 3.50072e-09, 3.87097e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (18.21, 2.12, 1.56732),  # 1
        (46.668, 1.74, None),
        (-16.094, 1.5, 1.835),
        (16.215, 0.12, None),
        (16.72, 4.45, 1.58913),  # 5
        (-18.435, 0.1, None),
        (81.333, 4.47, 1.58313),
        (-17.868, 0.5, None),
        (INF, d9, None),
        (-55.016, 2.84, 1.70154),  # 10
        (-20.78, 2.6, None),
        (-19.08, 1.5, 1.7433),
        (-990.983, 3.65, None),
        (-16.991, 1.5, 1.5168),
        (-42.013, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-4")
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
