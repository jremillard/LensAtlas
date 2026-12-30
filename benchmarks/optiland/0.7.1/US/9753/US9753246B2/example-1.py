"""Eyepiece for an electronic viewfinder, 3 elements, 24.22 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.0719, -8.4917e-05, -1.438e-06, 1.1146e-08),
    3: (-1.4918, 0.00011043, -2.583e-06, 2.433e-08),
    5: (-0.8176, 0.00015131, 1.0572e-06, -3.0732e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 18.0, None),  # 1
    (11.76754, 7.0, 1.4911),
    (-18.96709, 2.1, None),
    (28.62799, 2.2, 1.6355),
    (6.25153, 3.1, None),  # 5
    (10.95401, 3.6, 1.5346),
    (68.07911, 9.22, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9753246B2/example-1")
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
out["image"] = None  # this program cannot calculate it
print(json.dumps(out))
