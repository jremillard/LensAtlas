"""Camera lens, 7 elements, 1.92 mm, f/2.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.096  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.001062954, 9.513122e-05, -4.2725e-06, 7.038841e-08),
    4: (-1.0, 0.001748946, 8.412154e-06, 4.163666e-05, -2.452467e-06),
    13: (0.0, -0.003229336, 0.0001713128, -1.75586e-05, 6.737792e-08),
    14: (0.0, 0.001163219, 7.964022e-06, 8.021292e-07, -7.233551e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.852, 0.8, 1.835),  # 1
    (6.0, 1.9, None),
    (8.842, 0.8, 1.74),
    (3.0, 3.88, None),
    (-4.3, 2.5, 1.618),  # 5
    (-8.419, 0.1, None),
    (9.299, 1.3, 1.847),
    (-37.126, 0.5, None),
    (INF, 2.3, None),
    (5.158, 2.0, 1.593),  # 10
    (-4.179, 0.5, 1.847),
    (8.616, 0.36, None),
    (6.401, 2.27, 1.69),
    (-5.495, 3.15, None),
    (INF, 0.3, 1.517),  # 15
    (INF, 0.3, None),
    (INF, 0.5, 1.517),
    (INF, 0.54, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9983389B2/embodiment-4")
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
