"""Eyepiece for an electronic viewfinder, 4 elements, 24.36 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.96654, -8.2458e-05, -1.7787e-07, 0.0),
    7: (-0.68049, 8.6593e-05, -1.7091e-06, 1.4183e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 18.0, None),  # 1
    (15.33151, 3.2, 1.4911),
    (38.01281, 0.8, None),
    (14.36226, 4.2, 1.5244),
    (-68.73187, 1.9, None),  # 5
    (20.0, 1.8, 1.6355),
    (5.648, 3.3, None),
    (10.77978, 4.2, 1.5244),
    (991.21127, 9.14, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9753246B2/example-4")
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
out["image"] = None  # this program cannot calculate it
print(json.dumps(out))
