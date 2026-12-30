"""Dot projector lens, 3 lenses, 3.7 mm, NA 0.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.818, -0.979, 13.3, -88.1, 324.0, -453.0),
    2: (-2.37, -1.37, 24.3, -237.0, 1200.0, -2280.0),
    3: (0.821, -2.8, -18.3, 462.0, -4070.0, 19300.0),
    4: (-90.092, -2.16, 4.17, 23.1, -143.0, 290.0),
    5: (-46.983, 0.0126, -0.496, 1.19, -1.12, 0.456),
    6: (0.193, 0.0803, -0.0947, -0.0138, 0.312, -0.177),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.646, 0.395, 1.616),  # 1
    (1.289, 0.823, None),
    (-0.513, 0.266, 1.507),
    (14.889, 0.657, None),
    (5.288, 0.525, 1.616),  # 5
    (-1.233, 0.35, None),
    (INF, 300.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11314062B2/embodiment-2")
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
