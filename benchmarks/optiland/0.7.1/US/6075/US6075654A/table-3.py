"""Zoom lens, 9 elements, 23.58 to 91.08 mm, f/5.7 to 9.9. Optiland 0.7.1.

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

POSITIONS = {  # d7, d15, d19
    1: (1.215, 7.771, 4.100193),
    2: (7.487, 1.499, 49.533445),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0024559, -4.698024e-05, -4.017274e-07, -7.777721e-09, -1.773247e-10),
    15: (-0.5266358, 9.636409e-05, 4.45921e-07, 5.504593e-09, 1.806336e-10),
    16: (-1.2573678, 2.272877e-05, 4.98837e-08, 2.458134e-09, -3.671636e-13),
    17: (0.6945834, 9.168558e-06, -8.728985e-08, -7.295418e-09, 7.104474e-11),
}  # fmt: skip


def rows(d7, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (33.949, 1.25, 1.57462),  # 1
        (60.539, 0.89, None),
        (-24.124, 1.2, 1.834),
        (-314.036, 0.1, None),
        (12.742, 3.13, 1.48749),  # 5
        (500.956, 2.0, None),
        (INF, d7, None),
        (-15.0, 1.0, 1.69814),
        (-27.729, 0.1, None),
        (12.97, 1.72, 1.48749),  # 10
        (-77.67, 1.84, None),
        (19.243, 1.0, 1.834),
        (13.276, 0.46, None),
        (23.78, 1.92, 1.63915),
        (-24.707, d15, None),  # 15
        (-8.136, 1.4, 1.49023),
        (-12.175, 0.2, None),
        (-10.765, 1.3, 1.6598),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6075654A/table-3")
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
