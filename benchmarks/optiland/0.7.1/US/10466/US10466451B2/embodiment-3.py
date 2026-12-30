"""Infrared projection lens, 2 elements, 3.34 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.65438, 0.061668, 0.59039, -2.4289, 7.7639, -11.812, 7.5943),
    4: (4.1653, -0.021286, 1.08, -6.3584, 28.667, -62.459, 56.756),
    5: (-1.2968, -1.1934, 2.5743, -73.91, 560.14, -1751.0, 39.483),
    6: (0.10929, 0.065364, 0.20855, -1.1699, 8.6673, -21.232, 18.67),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.02, None),  # 1
    (INF, 0.02, None),
    (0.926, 0.584, 1.6112),
    (1.701, 1.2, None),
    (-0.819, 1.098, 1.6112),  # 5
    (-0.84, 0.65, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10466451B2/embodiment-3")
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
