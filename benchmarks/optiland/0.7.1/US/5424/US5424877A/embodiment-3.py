"""Endoscope objective, 6 elements, 1 mm, f/6.98. Optiland 0.7.1.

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
    3: (0.0, 0.24403, -0.10295, 0.0),
    11: (-1.1977, 0.0025649, -0.001836, -0.0005817),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2585, 1.7682),  # 1
    (1.8791, 0.4033, None),
    (3.161, 0.2068, 1.78472),
    (0.6553, 0.3213, None),
    (INF, 1.5612, 1.7725),  # 5
    (INF, 3.5025, 1.7725),
    (-2.5809, 1.4198, None),
    (4.5117, 1.3243, 1.51633),
    (-2.3261, 0.8355, 1.80518),
    (INF, 1.2068, 1.56384),  # 10
    (-3.7005, 4.52972, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5424877A/embodiment-3")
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
