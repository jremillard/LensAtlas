"""Telecentric projector lens with prism, 13.6 mm F/3, example 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.68  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0, -3.3182e-06, -6.8448e-09, -4.959e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (59.213, 4.0, 1.48749),  # 1
    (26.145, 13.2, None),
    (132.012, 5.0, 1.4927),
    (17.745, 45.0, None),
    (35.137, 3.0, 1.85),  # 5
    (21.523, 1.2, None),
    (INF, 1.0, None),
    (28.429, 3.5, 1.7552),
    (-167.639, 14.5, None),
    (174.597, 1.9, 1.7552),  # 10
    (31.502, 6.0, 1.618),
    (-60.985, 2.3, None),
    (-104.5, 2.0, 1.74),
    (32.501, 2.1, None),
    (37.86, 7.0, 1.618),  # 15
    (-44.78, 0.3, None),
    (115.137, 2.4, 1.74),
    (31.889, 4.1, None),
    (143.235, 5.0, 1.48749),
    (-48.763, 0.3, None),  # 20
    (42.427, 5.0, 1.48749),
    (-97.679, 10.0, None),
    (INF, 30.0, 1.5168),
    (INF, 0.8632581, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6275343B1/example-9")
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
