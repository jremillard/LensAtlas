"""Small lens for an image sensor, 2 elements, 3.6 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.3561, 0.00868733, -0.000269543, 5.01075e-06),
    2: (0.5354, -0.00942661, 0.00173404, -9.61295e-05),
    3: (-1.1624, 0.000805949, 0.000447873, 0.0),
    4: (-1.3098, 0.0157393, 0.00115998, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-4.632, 1.02, 1.5451),  # 1
    (3.959, 3.235, None),
    (2.119, 5.496, 1.5451),
    (-13.455, 1.8, None),
    (INF, 0.7, 1.51633),  # 5
    (INF, 1.741, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5251069A/example-13")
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
