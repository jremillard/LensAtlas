"""Telecentric projector lens with prism, 13.6 mm F/2.7, example 8. Optiland 0.7.1.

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
    4: (-1.0, 4.7499e-06, -6.6618e-09, -1.767e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (60.143, 4.0, 1.48749),  # 1
    (26.338, 13.2, None),
    (71.695, 5.0, 1.4927),
    (14.814, 45.0, None),
    (36.83, 3.0, 1.85),  # 5
    (22.912, 1.5, None),
    (INF, 0.7, None),
    (30.072, 3.5, 1.7552),
    (-112.407, 10.0, None),
    (51.037, 1.9, 1.74),  # 10
    (31.558, 2.0, None),
    (34.655, 6.5, 1.4931),
    (-33.461, 1.3, None),
    (-32.595, 2.0, 1.74),
    (36.697, 2.1, None),  # 15
    (40.227, 7.5, 1.4931),
    (-30.745, 0.3, None),
    (102.973, 2.4, 1.6815),
    (30.277, 4.1, None),
    (155.89, 5.5, 1.4931),  # 20
    (-45.887, 0.3, None),
    (38.02, 6.5, 1.4931),
    (-147.657, 8.0, None),
    (INF, 33.0, 1.5168),
    (INF, 0.7316591, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6275343B1/example-8")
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
