"""Endoscope objective, 6 elements, 1 mm, f/6.97. Optiland 0.7.1.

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
    3: (0.0, 0.24395, -0.13368, 0.0),
    11: (-1.0109, 0.00089242, -0.0010708, -0.00035392),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2485, 1.7682),  # 1
    (1.9132, 0.3877, None),
    (3.0543, 0.1988, 1.78472),
    (0.5842, 0.3061, None),
    (INF, 1.4979, 1.7725),  # 5
    (INF, 3.3695, 1.7725),
    (-2.4352, 1.4418, None),
    (4.0715, 1.3342, 1.51633),
    (-2.0505, 1.0438, 1.80518),
    (INF, 1.3683, 1.56384),  # 10
    (-3.8761, 4.44907, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5424877A/embodiment-5")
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
