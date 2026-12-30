"""Telecentric projector lens with prism, 13.6 mm F/3, example 6. Optiland 0.7.1.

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
    4: (-1.0, -4.2119e-06, -9.3369e-09, 5.6418e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (59.162, 4.0, 1.48749),  # 1
    (26.134, 13.2, None),
    (153.479, 5.0, 1.4927),
    (18.419, 45.0, None),
    (35.872, 3.0, 1.85),  # 5
    (21.19, 1.5, None),
    (INF, 0.7, None),
    (29.378, 3.5, 1.7552),
    (-178.054, 16.5, None),
    (90.864, 1.9, 1.7552),  # 10
    (31.425, 6.0, 1.618),
    (-43.387, 0.3, None),
    (-90.1, 2.0, 1.6815),
    (29.709, 2.1, None),
    (33.056, 7.0, 1.4931),  # 15
    (-40.667, 0.3, None),
    (169.674, 2.4, 1.6815),
    (30.391, 4.1, None),
    (111.899, 5.0, 1.4931),
    (-49.645, 0.3, None),  # 20
    (40.01, 5.0, 1.4931),
    (-189.313, 10.0, None),
    (INF, 30.0, 1.5168),
    (INF, 0.7871721, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6275343B1/example-6")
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
