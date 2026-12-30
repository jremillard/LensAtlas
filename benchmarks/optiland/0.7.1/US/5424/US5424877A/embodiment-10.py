"""Endoscope objective, 6 elements, 1 mm, f/6.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.19965, -0.10989, 0.0),
    11: (-1.2539, 0.0040453, -0.00057476, -6.3055e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2914, 1.7682),  # 1
    (1.2952, 0.4546, None),
    (3.0903, 0.2331, 1.78472),
    (0.8108, 0.3639, None),
    (INF, 1.7675, 1.7725),  # 5
    (INF, 3.9395, 1.7725),
    (-3.0726, 1.4999, None),
    (4.54, 1.7282, 1.51633),
    (-3.7309, 1.1408, 1.84666),
    (30.8611, 1.5032, 1.56384),  # 10
    (-4.4508, 4.92813, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5424877A/embodiment-10")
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
