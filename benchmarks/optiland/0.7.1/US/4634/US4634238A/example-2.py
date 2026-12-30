"""Projection television lens of three plastic lenses, 100 mm F/1.1, example 2. Optiland 0.7.1.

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
    1: (-1.0, -1.3608e-08, -2.5843e-11, 4.7488e-15, -4.1794e-19),
    3: (-1.0, 2.7053e-07, 1.781e-11, 3.6654e-14, -1.1041e-17),
    4: (-1.0, 4.7409e-07, -1.274e-11, -8.3934e-15, -1.444e-18),
    5: (-1.0, -5.9754e-06, 2.8544e-09, -3.8694e-13, -8.7292e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (155.293971, 4.4, 1.492),  # 1
    (220.44, 138.9, None),
    (58.548009, 30.9, 1.492),
    (-154.530844, 62.5, None),
    (-56.394582, 3.0, 1.492),  # 5
    (INF, 2.119295, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4634238A/example-2")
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
