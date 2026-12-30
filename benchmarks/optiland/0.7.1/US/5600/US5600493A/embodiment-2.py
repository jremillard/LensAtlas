"""Lens of two elements for reading a page, 0.112x, f/8, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.05  # no value depends on it
DISTANCE = 9.9533  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (3.122090672, -20.93197618, -115.3022439, -6086.01478, -17011.32267),
    4: (1.146958552, -10.58502925, -128.2518274, -9575.521918, -66048.02402),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.24918, 0.12596, 1.80645),  # 1
    (0.2969, 0.17473, None),
    (-0.25943, 0.10514, 1.49953),
    (-0.29334, 0.6, None),
    (INF, 0.028, 1.51825),  # 5
    (INF, 0.06683, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5600493A/embodiment-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
