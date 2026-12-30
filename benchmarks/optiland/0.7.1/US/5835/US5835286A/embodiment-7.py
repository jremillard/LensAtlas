"""Camera lens, 8 elements, 50.5 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.279e-06, -5.2925e-09, 3.1167e-12, -9.5978e-15),
    13: (0.0, 1.4228e-07, 1.9143e-09, -1.3915e-11, 2.6949e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (44.3183, 1.9, 1.53113),  # 1
    (34.6036, 0.1, None),
    (27.8357, 11.3587, 1.80518),
    (24.3295, 2.2463, None),
    (39.4816, 1.9, 1.80518),  # 5
    (19.4051, 7.3596, 1.618),
    (159.7589, 2.5666, None),
    (INF, 3.3943, None),
    (-70.1636, 1.9, 1.59551),
    (32.3298, 5.9685, 1.7725),  # 10
    (-231.1346, 0.1, None),
    (78.2979, 9.0156, 1.7725),
    (-47.7298, 23.0405, None),
    (-22.3576, 1.9, 1.51728),
    (-125.0438, 7.056166, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835286A/embodiment-7")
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
