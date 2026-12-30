"""Dot projector lens, 3 lenses, 3.38 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.5285, 0.17403, 0.08547, -0.37411, 1.2943, -2.004, 1.2411, -0.25877),
    2: (1.6762, 0.51397, 2.0099, -13.364, 372.3, -3813.0, 21958.0, -52625.0),
    3: (3.4122, 0.3078, 1.3245, 4.4444, -7.0268, 45.587, -213.99, 279.58),
    4: (0.3234, 0.64853, 0.070267, 3.3372, -11.37, 46.156, -100.47, 86.258),
    5: (1.3166, 0.5808, -0.27377, 2.558, -8.4375, 26.202, -48.557, 38.617),
    6: (-2.1044, -0.22184, 0.01086, 0.052973, -0.40158, 0.8017, -0.83079, 0.26656),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.0619, 0.9658, 1.79),  # 1
    (0.8063, 0.5334, None),
    (-1.4219, 0.6143, 1.53),
    (-0.9146, 0.0779, None),
    (-1.1873, 0.7586, 1.53),  # 5
    (-1.0189, 0.05, None),
    (INF, 500.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11137573B2/example-1")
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
