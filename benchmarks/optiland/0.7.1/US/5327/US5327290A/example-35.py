"""Zoom lens, 4 elements, 39.3 to 77.6 mm, f/3.6 to 7.1. Optiland 0.7.1.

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
    1: (10.281, 11.376238),
    2: (4.77, 29.925835),
    3: (2.195, 47.018089),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.05906, -5.9352e-05, -2.8408e-07, -7.5442e-09, 2.2547e-10, -3.7254e-12),
    4: (0.5368, 4.2112e-05, 3.9801e-07, 3.8496e-09, 1.4341e-11, -6.0344e-14),
    5: (-0.01683, 4.613e-05, -9.5564e-08, 7.3399e-09, -5.5232e-11, 3.5505e-14),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (27.369, 6.042, 1.84666),  # 1
        (15.687, 4.331, None),
        (36.087, 4.523, 1.5168),
        (-12.241, d4, None),
        (-32.917, 3.134, 1.5834),  # 5
        (-24.92, 5.963, None),
        (-11.416, 1.044, 1.7425),
        (-43.715, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-35")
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
