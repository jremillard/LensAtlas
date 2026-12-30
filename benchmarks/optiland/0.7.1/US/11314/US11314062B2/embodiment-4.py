"""Dot projector lens, 3 lenses, 3.7 mm, NA 0.2. Optiland 0.7.1.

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
    1: (-0.735, -0.74, 6.7, -38.6, 126.0, -151.0),
    2: (0.738, -1.33, 11.0, -93.2, 412.0, -650.0),
    3: (0.044, -5.13, -17.4, 225.0, -555.0, 1010.0),
    4: (16.802, -3.34, 12.3, -14.9, 37.0, -197.0),
    5: (40.038, 0.0457, -0.5, 0.975, -0.671, 0.138),
    6: (-0.203, 0.0532, -0.0818, -0.00435, 0.117, -0.0203),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.663, 0.428, 1.616),  # 1
    (1.595, 0.705, None),
    (-0.596, 0.2, 1.507),
    (2.063, 0.703, None),
    (54.356, 0.573, 1.616),  # 5
    (-1.067, 0.35, None),
    (INF, 300.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11314062B2/embodiment-4")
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
