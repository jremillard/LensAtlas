"""Camera lens, 3 elements, 4.3 mm, f/4. Optiland 0.7.1.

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
    2: (-19.8829, -0.0294376, -0.228908, 0.64959, -0.786874),
    3: (-7.14362, -0.255662, 0.20903, -0.126093, 0.0126205),
    4: (-1.87028, 0.0282005, 0.0598744, -0.0054601, -0.0524608),
    5: (-4.39021, 0.0636128, 0.00574008, 0.000100085, -0.00276199),
    6: (-4.01555, -0.000987994, -0.000988041, 0.000384284, -4.43128e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (7.0, 1.3, 1.80572),
    (-1.491, 0.35, None),
    (-0.752, 0.9, 1.8331),
    (-2.196, 0.59, None),  # 5
    (3.434, 1.3, 1.5094),
    (94.939, 0.93, None),
    (INF, 0.45, 1.51633),
    (INF, 0.2, None),
    (INF, 0.3, 1.51633),  # 10
    (INF, 0.559416, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7035023B2/example-6")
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
