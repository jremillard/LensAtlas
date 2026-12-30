"""Zoom lens, 10 elements, 28.8 to 78.503 mm, f/4.1 to 11.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (11.9991, 2.825244),
    2: (5.6215, 19.43958),
    3: (1.5718, 48.209921),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -4.35e-06, 1.138e-07, -6.877e-10, 1.053e-12),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (19.971, 2.3, 1.72342),  # 1
        (27.854, 2.7, None),
        (-22.23, 1.6, 1.84042),
        (51.474, 2.0, None),
        (25.157, 1.1, 1.80411),  # 5
        (11.054, 4.1, 1.51823),
        (-31.668, 0.2, None),
        (21.715, 4.0, 1.51823),
        (-10.792, 1.1, 1.79631),
        (-16.642, 2.69, None),  # 10
        (INF, 1.2, 1.54814),
        (-71.806, d12, None),
        (-20.681, 3.3, 1.78797),
        (-12.645, 2.5, None),
        (-10.815, 1.2, 1.86994),  # 15
        (-25.89, 2.9, None),
        (-15.0, 1.3, 1.49782),
        (-114.79, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5144489A/embodiment-15")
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
