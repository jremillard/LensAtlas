"""Camera lens, 6 elements, 14.31 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.72  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.747, 0.0001159, 3.424e-07, 1.676e-08, -7.124e-10, -1.838e-12),
    6: (0.0, -0.0001285, 1.061e-08, -3.409e-08, 1.263e-09, 0.0),
    12: (0.0, -6.106e-05, -3.633e-07, -2.844e-09, -6.295e-11, -1.212e-14),
    13: (-0.235, 7.658e-05, 8.896e-09, 5.568e-09, -1.874e-11, -9.4e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.231, 1.186, 1.42),  # 1
    (6.937, 2.949, None),
    (13.103, 1.531, 1.93),
    (21.037, 3.326, None),
    (INF, 2.453, None),  # 5
    (-13.204, 0.984, 1.73),
    (946.675, 0.268, None),
    (65.268, 3.886, 1.92),
    (-11.9, 1.377, None),
    (-7.528, 1.35, 1.85),  # 10
    (-11.376, 0.298, None),
    (-33.001, 5.046, 1.55),
    (-8.53, 20.228, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9612419B2/embodiment-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
