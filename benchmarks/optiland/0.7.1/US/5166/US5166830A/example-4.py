"""Two-lens aspheric bar code reader lens, 21.15 mm, f/10.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.2906, -0.00015274, 2.3856e-06, -4.1937e-07, -5.7617e-08),
    2: (3.4085, -0.00091084, -0.00035453, 8.6884e-17, 3.4131e-20),
    4: (3.4085, 0.00091084, 0.00035453, -8.6884e-17, -3.4131e-20),
    5: (0.2906, 0.00015274, -2.3856e-06, 4.1937e-07, 5.7617e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.5094, 3.75, 1.4892),  # 1
    (4.8377, 1.4571, None),
    (INF, 1.4571, None),
    (-4.8377, 3.75, 1.4892),
    (-4.5094, 23.448, None),  # 5
    (INF, 0.7, 1.514),
    (INF, 0.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5166830A/example-4")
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
out["f1"] = focal_length(lens)
print(json.dumps(out))
