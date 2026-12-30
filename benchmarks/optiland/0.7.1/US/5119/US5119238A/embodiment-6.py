"""Endoscope objective F/2.23, field 132.8 degrees. Optiland 0.7.1.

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
    10: (-0.883, -0.0055925, 0.014314, -0.0021685),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.8881, 0.5594, 1.883),  # 1
    (1.2769, 0.7832, None),
    (-16.4783, 0.8392, 1.8335),
    (-2.5762, 0.4336, None),
    (INF, 0.042, None),  # 5
    (INF, 1.1469, 1.72916),
    (-1.4238, 0.4196, 1.8335),
    (-5.1105, 0.1399, None),
    (INF, 1.7762, 1.56384),
    (-1.5832, 0.2797, None),  # 10
    (4.0643, 1.958, 1.72916),
    (-2.2727, 0.9091, 1.8335),
    (INF, 0.05193888, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5119238A/embodiment-6")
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
