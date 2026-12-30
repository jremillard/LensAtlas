"""Camera lens, 6 elements, 18.49 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.92  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 0.000268967, -4.58263e-07, 4.00133e-07, -1.35475e-08, 3.17395e-10, -1.3671e-12),
    10: (0.0, 8.14051e-05, -5.35844e-06, 0.0, 0.0, 0.0, 0.0),
    11: (8.84476, 0.000457704, 2.52368e-06, 6.66033e-09, 3.97299e-09, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (21.912, 0.8, 1.58313),  # 1
    (13.136, 2.36, None),
    (-21.409, 0.6, 1.6398),
    (8.362, 2.87, 1.883),
    (-24.803, 1.1, None),  # 5
    (INF, 1.2, None),
    (13.834, 2.69, 1.883),
    (-8.699, 0.5, 1.68893),
    (11.805, 1.46, None),
    (-19.158, 1.0, 1.85135),  # 10
    (-19.589, 12.755, None),
    (INF, 1.4, 1.51633),
    (INF, 0.69949, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10845572B2/example-2")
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
