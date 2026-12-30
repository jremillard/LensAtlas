"""Small lens for an image sensor, 2 elements, 2.43 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0154, 0.0123166, -0.000790303, 2.65373e-05),
    2: (-0.1522, -0.00990593, 0.00415368, -0.000562239),
    3: (-0.9382, -0.000917848, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-6.091, 1.0, 1.5451),  # 1
    (2.35, 3.708, None),
    (2.219, 4.964, 1.5451),
    (-4.684, 0.5, None),
    (INF, 0.7, 1.51633),  # 5
    (INF, 2.8295, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5251069A/example-17")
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
