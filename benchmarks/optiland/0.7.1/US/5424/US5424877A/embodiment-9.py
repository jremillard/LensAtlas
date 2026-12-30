"""Endoscope objective, 6 elements, 1 mm, f/6.89. Optiland 0.7.1.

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
    3: (0.0, 0.18429, -0.035216, 0.0),
    11: (-1.274, 0.0037727, -0.0011271, -0.00022503),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3012, 1.7682),  # 1
    (1.261, 0.4699, None),
    (2.9569, 0.241, 1.78472),
    (0.8227, 0.3765, None),
    (INF, 1.8272, 1.7725),  # 5
    (INF, 4.0723, 1.7725),
    (-3.1683, 1.5747, None),
    (4.8056, 1.7863, 1.51633),
    (-3.8637, 1.1775, 1.84666),
    (26.5208, 1.5625, 1.56384),  # 10
    (-4.4008, 5.11528, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5424877A/embodiment-9")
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
