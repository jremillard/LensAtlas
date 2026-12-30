"""Endoscope objective, 6 elements, 1 mm, f/7.15. Optiland 0.7.1.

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
    3: (0.0, 0.14395, -0.0062561),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2324, 1.769),  # 1
    (INF, 0.1162, None),
    (2.7796, 0.5035, 1.78472),
    (0.4416, 0.2324, None),
    (INF, 1.2018, 1.8061),  # 5
    (INF, 1.8199, 1.8061),
    (-1.3028, 0.1743, None),
    (2.8753, 1.075, 1.60311),
    (-1.0855, 0.2324, 1.84666),
    (-3.0961, 0.2906, None),  # 10
    (-0.985, 0.3487, 1.84666),
    (-9.365, 0.1569, None),
    (2.7196, 0.6334, 1.6516),
    (-2.7196, 1.499492, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5005957A/embodiment-4")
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
