"""Zoom projection lens, 13 elements, 15.97 to 30.98 mm, f/2.29 to 3.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d9, d11, d22, d26
    1: (1.09, 2.29, 25.43, 34.0, 0.479862),
    2: (5.16, 2.65, 12.34, 42.66, 0.462186),
    3: (2.66, 3.1, 0.79, 56.25, 0.4818158),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (1.9761, 3.15232e-05, -1.03019e-07, 1.35165e-09, -8.66827e-12, 2.83638e-14),
    17: (2.01227, 2.26399e-05, -6.48867e-09, -7.77986e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d9, d11, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (161.045, 2.27, 1.62041),  # 1
        (-297.677, d2, None),
        (77.243, 2.0, 1.81474),
        (13.519, 5.91, None),
        (-26.677, 1.5, 1.70154),  # 5
        (21.247, 4.35, 1.80518),
        (-39.37, 2.73, None),
        (-12.571, 2.02, 1.8061),
        (-24.665, d9, None),
        (-129.317, 5.0, 1.713),  # 10
        (-31.038, d11, None),
        (25.739, 5.49, 1.497),
        (-77.488, 0.2, None),
        (33.6, 2.95, 1.497),
        (149.178, 5.03, None),  # 15
        (-31.119, 4.01, 1.80139),
        (-77.222, 2.52, None),
        (-158.704, 2.97, 1.5168),
        (-23.759, 0.2, None),
        (-181.225, 1.4, 1.8061),  # 20
        (17.3, 5.67, 1.48749),
        (-36.254, d22, None),
        (50.702, 3.0, 1.8061),
        (INF, 0.66, None),
        (INF, 3.0, 1.48745),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7548378B2/table-12")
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
