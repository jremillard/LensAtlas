"""Projection television lens of three plastic lenses, 100 mm F/1.1, example 4. Optiland 0.7.1.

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
    1: (-1.0, -6.7867e-08, -1.5768e-11, 2.8799e-15, -1.4631e-19),
    3: (-1.0, 2.0467e-07, 3.2218e-11, -1.5464e-14, 5.8936e-18),
    4: (-1.0, 4.2749e-07, -5.0588e-11, 3.0445e-16, 3.0026e-18),
    5: (-1.0, -4.3988e-06, 7.6661e-10, 7.4497e-13, -7.861e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (961.556953, 2.7, 1.492),  # 1
    (INF, 139.4, None),
    (62.177454, 31.0, 1.492),
    (-148.385565, 69.2, None),
    (-57.847606, 3.0, 1.492),  # 5
    (INF, 2.564081, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4634238A/example-4")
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
