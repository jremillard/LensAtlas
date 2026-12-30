"""Endoscope objective, 6 elements, 1 mm, f/6.06. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.10046, 6.8773e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2486, 1.769),  # 1
    (INF, 0.1657, None),
    (3.2886, 0.4143, 1.8061),
    (0.5513, 0.3314, None),
    (INF, 1.3523, 1.8061),  # 5
    (INF, 2.9559, 1.8061),
    (-1.7553, 0.2486, None),
    (76.0049, 1.2428, 1.60311),
    (-1.1701, 0.3314, 1.84666),
    (-3.0256, 0.6628, None),  # 10
    (-10.0965, 0.4971, 1.78472),
    (INF, 1.0439, 1.6968),
    (-5.9017, 1.960285, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5005957A/embodiment-16")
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
