"""Endoscope objective, 7 elements, 1 mm, f/6.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    3: (0.0, 0.19416),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1195, 1.769),  # 1
    (INF, 0.0598, None),
    (7.6111, 0.3885, 1.78472),
    (INF, 0.1195, 1.58144),
    (0.3752, 0.2391, None),  # 5
    (INF, 0.7553, 1.8061),
    (INF, 2.042, 1.8061),
    (-1.2914, 0.0897, None),
    (2.4782, 0.8966, 1.60311),
    (-0.9432, 0.2989, 1.84666),  # 10
    (-4.1375, 0.8458, None),
    (-0.8129, 0.2989, 1.58144),
    (INF, 0.6874, 1.60311),
    (-1.1904, 0.874282, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5005957A/embodiment-17")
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
