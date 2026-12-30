"""Zoom lens, 4 elements, 39.3 to 86.6 mm, f/3.6 to 8. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8
    1: (12.461, 10.447536),
    2: (7.385, 27.315059),
    3: (4.0, 52.077633),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.1243, -0.00013352, -2.2319e-07, -1.8564e-08, 2.7791e-10, -2.9732e-12),
    2: (0.5798, -9.7176e-05, -1.8961e-07, 2.099e-09, -5.8572e-11, -5.0061e-13),
    5: (-0.05459, 7.0385e-05, 1.7433e-07, 1.3345e-08, -2.7731e-10, 1.8257e-12),
    6: (-0.00434, 8.7637e-06, 2.7499e-07, -3.2285e-09, 2.3672e-13, -1.3116e-14),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (22.992, 2.943, 1.84666),  # 1
        (15.542, 4.284, None),
        (53.885, 5.221, 1.5168),
        (-12.305, d4, None),
        (-34.385, 2.4, 1.5834),  # 5
        (-28.763, 5.8, None),
        (-10.364, 1.044, 1.7425),
        (-31.13, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-36")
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
