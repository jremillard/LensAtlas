"""Projection television lens of three plastic lenses, 100 mm F/1.1, example 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, 6.0987e-08, -2.0408e-11, 1.6542e-15, -1.2988e-19),
    3: (-1.0, 2.0912e-07, 3.5828e-11, -1.0885e-14, 6.2769e-18),
    4: (-1.0, 4.8396e-07, -6.3388e-11, 8.4568e-15, 1.5954e-18),
    5: (-1.0, -3.9561e-06, 4.1021e-10, 9.0286e-13, -8.7917e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (99.597626, 2.7, 1.492),  # 1
    (111.15, 138.9, None),
    (61.899574, 30.9, 1.492),
    (-145.768345, 68.6, None),
    (-56.183563, 3.0, 1.492),  # 5
    (INF, 2.15921, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4634238A/example-5")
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
