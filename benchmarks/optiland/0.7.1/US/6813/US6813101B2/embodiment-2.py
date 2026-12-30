"""Camera lens, 2 elements, 2.89 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-301.0, 0.0, -0.14137, 0.0, 0.11724, 0.0, 0.068958, 0.0, 0.017474),
    3: (1.5855, 0.0, 0.41107, 0.0, -0.49092, 0.0, 0.3665, 0.0, 0.19335),
    4: (-28.6694, 0.0099562, 0.57773, -0.55167, 0.050935, 0.08476, 0.016604, 0.018845, -0.029601),
    5: (299.0, -0.02332, 0.21545, 0.0065725, -0.15041, 0.11021, 0.049791, -0.047642, -0.0097171),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (-6.2341, 1.1, 1.50614),
    (-1.4222, 0.25, None),
    (10.3042, 1.1, 1.50614),
    (INF, 1.59, None),  # 5
    (INF, 0.8, 1.5168),
    (INF, 0.01495396, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6813101B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
