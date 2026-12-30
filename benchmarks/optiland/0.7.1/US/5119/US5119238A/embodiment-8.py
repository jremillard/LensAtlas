"""Endoscope objective F/2.271, field 152.9 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-2.0132, 0.0050514, 0.0020009, 4.771e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.3436, 0.6343, 1.883),  # 1
    (1.2606, 1.0307, None),
    (INF, 0.8721, 1.8335),
    (-2.6133, 0.3806, None),
    (INF, 0.3171, None),  # 5
    (-3.0192, 0.4599, 1.8335),
    (8.2901, 1.2527, 1.72916),
    (-2.3516, 0.1586, None),
    (4.8681, 2.0456, 1.56384),
    (-2.2238, 0.3171, None),  # 10
    (10.2453, 1.7919, 1.72916),
    (-2.5498, 0.717, 1.8335),
    (INF, 0.07361097, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5119238A/embodiment-8")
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
out["image_height"] = None  # this program cannot calculate it
print(json.dumps(out))
