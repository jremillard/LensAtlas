"""Miniature camera lens, 3 elements, 4.5 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (11.5337, -0.0857102, 0.0408806, -0.404333, 0.380692),
    3: (-4.47773, -0.28143, 0.2437, -0.219842, 0.0715971),
    4: (-1.94984, -0.0792771, 0.190049, -0.190377, 0.0824546),
    5: (-3.3598, 0.0224381, 0.0306595, -0.0134054, 0.00219811),
    6: (-5.72559, 0.00529837, -0.000320106, 5.79967e-05, -2.83865e-06),
    7: (-23.5691, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (3.845, 1.3, 1.49171),
    (-1.187, 0.45, None),
    (-0.668, 1.0, 1.58306),
    (-2.931, 0.27, None),  # 5
    (1.695, 1.45, 1.49171),
    (5.54, 0.5, None),
    (INF, 0.75, 1.51633),
    (INF, 1.021073, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7035023B2/example-7")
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
