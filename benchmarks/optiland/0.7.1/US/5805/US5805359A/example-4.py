"""Camera lens, 8 elements, 28.25 mm, f/2.82. Optiland 0.7.1.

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
    4: (0.0, 7.8002e-07, -1.7613e-08, 1.7098e-10, -1.4588e-12),
    14: (0.0561, -5.0025e-05, 8.0207e-07, -7.1319e-09, 2.4072e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (82.6312, 2.33, 1.48749),  # 1
    (16.2594, 3.431, None),
    (22.6416, 4.835, 1.84666),
    (22.0253, 5.079, None),
    (17.8591, 6.032, 1.80518),  # 5
    (8.998, 3.916, 1.56965),
    (-48.7978, 0.834, None),
    (INF, 1.735, None),
    (-18.0589, 2.655, 1.58215),
    (18.7548, 4.472, 1.7725),  # 10
    (-22.6718, 5.483, None),
    (585.5052, 2.502, 1.741),
    (-42.041, 11.595, None),
    (-13.3155, 0.95, 1.48749),
    (-37.0931, 9.796947, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805359A/example-4")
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
