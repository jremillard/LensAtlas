"""Endoscope objective, 7 elements, 3.849 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-2.6474, -0.00026149, 0.0008879, -1.2935e-05),
    2: (0.3418, 0.00051464, 2.3016e-05, -2.7431e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.6352, 0.7, 1.883),  # 1
    (1.8674, 3.9106, None),
    (-16.0896, 2.0, 1.697),
    (4.0931, 2.0, 1.6727),
    (-5.3191, 0.5, None),  # 5
    (INF, 1.0, 1.51633),
    (INF, 1.3, None),
    (-45.2022, 1.4, 1.53256),
    (-2.7134, 0.5, 1.84666),
    (-4.115, 0.1, None),  # 10
    (5.6043, 1.6, 1.72916),
    (-7.054, 0.5, 1.72825),
    (4.4921, 1.8, None),
    (INF, 3.5, 1.54869),
    (INF, 7.718, 1.695),  # 15
    (INF, 0.002, None),
    (INF, 1.082, 1.695),
    (INF, -1.211088, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4976524A/embodiment-3")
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
