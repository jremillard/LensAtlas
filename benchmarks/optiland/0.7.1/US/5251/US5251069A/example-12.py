"""Miniature camera lens, 2 elements, 3.61 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 4
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.402, 0.00864316, -0.000266607, 4.92237e-06, 0.0),
    2: (0.5789, -0.00986545, 0.00168617, -9.83242e-05, 8.24091e-08),
    3: (-1.1079, -0.000780549, 0.000374558, 0.0, 0.0),
    4: (-1.3098, 0.0209934, -0.0165218, 0.011806, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-4.587, 1.0, 1.5451),  # 1
    (3.949, 3.183, None),
    (2.207, 5.884, 1.5451),
    (-9.032, 1.8, None),
    (INF, 0.7, 1.51633),  # 5
    (INF, 1.826875, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5251069A/example-12")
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
