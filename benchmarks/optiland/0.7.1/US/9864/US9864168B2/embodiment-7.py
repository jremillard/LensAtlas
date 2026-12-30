"""Near-infrared lens, 4 elements, 3.798 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.00146, -0.0302, -0.291, 0.273, -0.398),
    2: (0.0, 0.111, -0.0306, 0.0, 0.0),
    4: (3.47, 0.0199, 0.378, 0.00558, 0.0),
    5: (-0.91, 0.301, 0.149, 0.0, 0.0),
    6: (-28.5, -3.34, -3.11, 0.0, 0.0),
    7: (0.0, 6.75, -53.2, 0.0, 0.0),
    8: (0.0, 1.34, 8.28, -16.0, 0.0),
    9: (0.0, -1.45, 14.8, 3.31, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.926, 0.46, 1.6175),  # 1
    (-8.56, 0.014829, None),
    (INF, 0.02, None),
    (1.87, 0.300369, 1.6175),
    (0.887, 0.615285, None),  # 5
    (-0.751, 0.2, 1.6175),
    (0.606, 0.281892, None),
    (2.45, 0.231201, 1.6175),
    (-1.12, 0.1, None),
    (INF, 0.3, 1.5085),  # 10
    (INF, 0.1, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9864168B2/embodiment-7")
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
